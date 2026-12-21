'''Git change and AI-assisted commit workflows.'''

__all__ = ['main', 'tui', 'generate_suggestions']

from string import Template
from pathlib import Path
from typing import Literal
from git import GitCommandError, Repo
from ollama import chat

from packer.config import _input_via_text_editor, all_settings
from packer.custom_modules.etf import print_colored_text, bool_answer

MODIFICATIONS_TYPES = Literal['a', 'c', 'f']

def _confirm_before_commit(git_message: str, input_via_editor, retry_count: int = 2) -> bool:
    '''
    Ask for a final confirmation before committing, through the text editor.

    Opens a temporary file in the user's text editor containing the commit message
    that is about to be created, together with a comment instructing the user to
    enter one of y, n, 0, 1, yes or no. The entered answer is evaluated with
    bool_answer. Empty or unrecognized answers are re-prompted up to retry_count
    times, after which the commit is cancelled.

    :param git_message: The commit message that is about to be created.
    :type git_message: str
    :param input_via_editor: Callable that opens the text editor with the given text and returns the edited result.
    :param retry_count: How many times to re-prompt on an invalid or empty answer (default is 2).
    :type retry_count: int
    :return: True if the user confirmed the commit, False if it should be cancelled.
    :rtype: bool
    '''

    summary = '\n'.join(f'#   {line}' for line in git_message.splitlines()) or '#   (empty commit message)'
    template = (
        '# Packer: Final confirmation before committing!\n'
        '# Enter one of: y, n, 0, 1, yes or no. Any other answer cancels the commit.\n'
        '#\n'
        '# About to commit:\n'
        f'{summary}\n'
        '#\n'
        '# Write your answer on a new line below (without the #):\n'
    )

    attempts = 0
    while attempts <= retry_count:
        content = input_via_editor(template)
        answer_lines = [line.strip() for line in content.splitlines() if line.strip() and not line.strip().startswith('#')]
        result = bool_answer(answer_lines[0] if answer_lines else '')
        if result is not None:
            return result

        attempts += 1
        if attempts <= retry_count:
            print_colored_text('Please enter a valid confirmation: y, n, 0, 1, yes or no.', [255, 255, 0])

    print_colored_text('No valid confirmation was provided, cancelling the commit.', [255, 0, 0])
    return False


def main(git_directory: str | Path = '.', modification_types: list[MODIFICATIONS_TYPES] | list[list[MODIFICATIONS_TYPES | str]] = ['c'], overall_description: str = None,
         text_editor: str = all_settings.text_editor, wait_flag: str = all_settings.wait_flag,
         ai_summary: bool = True,
         check_todo: bool = True, todo_rel_path: str = '/dev/TODO.md', list_start_identifier: str = 'before committing', list_end_identifier: str = '#',
         bullet_summary_prompt = all_settings.changes_summary_prompt, high_level_summary_prompt = all_settings.high_level_summary_prompt,
         model: str = all_settings.model, verbose: bool = True, no_index: bool = False, confirm: bool | None = None):
    '''
    Opens a temporary file in the specified text editor for describing the project's modification

    This function creates a temporary file, opens it in the specified text editor,
    waits for the editor to close, and then removes the temporary file. Afterwards updates the changelog
    and commits it with the commit message as the project's entered modification as the user had.

    :param git_directory: The root directory of the project (default is '.')
    :type git_directory: str | Path
    :param modification_types: A list of modification types (a = added, c = changed, f = fixed) or type-description pairs, like [['a', 'Added a button.']] (default is ['c'])
    :type modification_types: list[MODIFICATIONS_TYPES] | list[list[MODIFICATIONS_TYPES | str]]
    :param overall_description: The overall description of the modifications, if there are multiple (default is None)
    :type overall_description: str
    :param ai_summary: Whether to generate an AI summary of the changes (default is True)
    :type ai_summary: bool
    :param check_todo: Whether to check for TODO items before committing (default is True)
    :type check_todo: bool
    :param todo_rel_path: The relative path to the TODO file (default is '/dev/TODO.md')
    :type todo_rel_path: str
    :param list_start_identifier: The identifier for the start of the TODO list (default is 'before committing')
    :type list_start_identifier: str
    :param list_end_identifier: The identifier for the end of the TODO list (default is '#')
    :type list_end_identifier: str
    :param verbose: Whether to print verbose output (default is True)
    :type verbose: bool
    :param bullet_summary_prompt: The prompt template for generating bullet point summaries (default is all_settings.changes_summary_prompt)
    :type bullet_summary_prompt: list[dict]
    :param high_level_summary_prompt: The prompt template for generating high-level summaries (default is all_settings.high_level_summary_prompt)
    :type high_level_summary_prompt: list[dict]
    :param model: The AI model to use for generating summaries (default is all_settings.model)
    :type model: str
    :param no_index: Whether to disable automatic full git indexation of the project (default is False)
    :type no_index: bool
    :param confirm: Whether to ask for a final confirmation before committing. When None, falls back to the confirm_before_commit user setting (default is None)
    :type confirm: bool | None
    '''

    if isinstance(modification_types[0], (list, tuple)):
        ai_summary = False
        full_modifications = True

    def input_via_text_editor(message: str) -> str:
        '''
        Opens a temporary file in the specified text editor for user input.

        :param message: The initial message to display in the text editor
        :type message: str
        :return: The user's input from the text editor
        :rtype: str
        '''
        return _input_via_text_editor(message, text_editor=text_editor, wait_flag=wait_flag)

    if check_todo:
        with open(f'{git_directory}{todo_rel_path}') as f:
            content = f.read().lower()

        list_start = content.find(list_start_identifier)
        list_end = content.find(list_end_identifier, list_start)

        before_committing_list = content[list_start + len(list_start_identifier):list_end].lstrip(':').strip()

        if before_committing_list:
            print_colored_text(f'{list_start_identifier} task/s found, please delete them from the list once finished!\nList:\n{before_committing_list}', [255, 0, 0])
            return


    repo = Repo(git_directory)

    if ai_summary:
        if no_index:
            diff_text = repo.git.diff('--cached', unified=3)
        else:
            diff_text = repo.git.diff(unified=3)

        # Update prompts with runtime data
        summary_data = {
                'diff': diff_text,
                'changes': ','.join(modification_types)
            }

        bullet_summary_prompt[1]['content'] = Template(bullet_summary_prompt[1 if bullet_summary_prompt[1]['role'] == 'user' else 0]['content']).substitute(summary_data)
        if verbose:
            print('Generating bullet summary...')
        bullet_summary = chat(
        model=model,
        messages=bullet_summary_prompt
        )['message']['content'].strip()


        high_level_summary_data = {
            'bullet_summary': bullet_summary
        }

        high_level_summary_prompt[1]['content'] = Template(high_level_summary_prompt[1 if high_level_summary_prompt[1]['role'] == 'user' else 0]['content']).substitute(high_level_summary_data)
        if verbose:
            print('Generating high level summary...')
        high_level_summary = chat(
        model=model,
        messages=high_level_summary_prompt
        )['message']['content'].strip()



    with open(f'{git_directory}/CHANGELOG.md', 'r') as f:
        full_changelog = f.read()

    messages = modification_types if full_modifications else []

    if not full_modifications:
        for i, modification_type in enumerate(modification_types):

            if ai_summary:
                bullet_summary_list = bullet_summary.splitlines()
                message = bullet_summary_list[i] if len(bullet_summary_list) > i else 'AI didn\'t generate anything...'
            else:
                message = ''

            message = input_via_text_editor(message)
            messages.append([modification_type, message])


    for modification_type, message in messages:
        match modification_type:
            case 'a':
                modification_type = 'Added'
                end = full_changelog.find('### Changed') - 2
            case 'c':
                end = full_changelog.find('### Fixed') - 2
                modification_type = 'Changed'
            case 'f':
                end = full_changelog.find('---') - 2
                modification_type = 'Fixed'

        message = message.lstrip('-')
        message = message.lstrip()
        if message.lower().startswith(modification_type.lower()):
            message = message[len(modification_type):].lstrip()
        message = message.strip()

        message = f'{message[:1].capitalize()}{message[1:]}'
        if not message.endswith('.'):
            message = f'{message}.'

        full_changelog = f'{full_changelog[0: end]}\n- {message} {full_changelog[end:]}'

    with open(f'{git_directory}/CHANGELOG.md', 'w') as f:
        f.write(full_changelog)

    if len(messages) > 1:
        git_message = f'feat: {input_via_text_editor(high_level_summary if ai_summary else overall_description)}\n\n'
        for message in messages:
            git_message += f'- {message[0]}: {message[1]}\n'
    else:
        git_message = f'{messages[0][0]}: {messages[0][1]}'

    if confirm is None:
        confirm = all_settings.confirm_before_commit

    if confirm:
        if not _confirm_before_commit(git_message, input_via_text_editor):
            print_colored_text('Commit cancelled by the confirmation prompt, nothing was committed or pushed.', [255, 255, 0])
            return

    if no_index:
        repo.git.add('CHANGELOG.md')
    else:
        repo.git.add(all=True)
    try:
        repo.git.commit('-S', '-m', git_message)
    except GitCommandError:
        try:
            if verbose:
                print_colored_text('Fallback to unsigned commit...', [255, 255, 0])
            repo.git.commit('-m', git_message)
        except GitCommandError as e:
            if verbose:
                print_colored_text(f'Something went wrong while committing: {e}', [255, 0, 0])

    repo.remotes.origin.push()

def tui(changes: list[MODIFICATIONS_TYPES] | list[list[MODIFICATIONS_TYPES | str]] | None = None, overall_description: str | None = None, ai_suggestions: bool = True, no_index: bool = False) -> tuple[list[str] | list[list[MODIFICATIONS_TYPES | str]], str | None, bool]:
    '''
    Launches a text-based user interface for creating project change logs and committing them.

    This function is intended to be used as an entry point for a TUI that guides the user
    through creating changelog entries and committing them to the repository.

    :param changes: A list of modification types (a = added, c = changed, f = fixed) or type-description pairs, like [['a', 'Added a button.']] (default is None)
    :type changes: list[MODIFICATIONS_TYPES] | list[list[MODIFICATIONS_TYPES | str]] | None
    :param overall_description: An overall description of the modifications, if there are multiple (default is None)
    :type overall_description: str | None
    :param ai_suggestions: Whether to generate AI suggestions for the changes (default is True)
    :type ai_suggestions: bool
    :return: A tuple containing the changes, overall description, and whether automatic full git indexation is disabled
    :rtype: tuple[list[str] | list[list[MODIFICATIONS_TYPES | str]], str | None, bool]
    '''

    if ai_suggestions:
        try:
            print(f'AI suggestions:\n{generate_suggestions(no_index=no_index)}')
        except KeyboardInterrupt:
            print_colored_text('Skipping AI suggestions...', [0, 255, 0])

    if not changes:
        amount = int(input('Enter the amount of changes: '))
        if amount > 1:
            print_colored_text('Enter each change idvidually, both in terminal and text editor.', [255, 255, 0])

        changes = []
        for _ in range(amount):
            changes.append(input('Enter the modification type [a, c, f] ').strip().lower())

    if not overall_description:
        if len(changes) > 1:
            overall_description = input('High level description for all changes together [None] ').strip()
        else:
            overall_description = None

    return (changes, overall_description, no_index)

def generate_suggestions(git_directory: str | Path = '.', suggestions_prompt = all_settings.suggestions_prompt, model: str = all_settings.model, verbose: bool = True, no_index: bool = False) -> str:
    '''
    Generates AI suggestions for the changes based on the current git diff.

    :param git_directory: The root directory of the project (default is '.')
    :type git_directory: str | Path
    :param suggestions_prompt: The prompt template for generating AI suggestions (default is all_settings.suggestions_prompt)
    :type suggestions_prompt: list[dict]
    :param model: The AI model to use for generating suggestions (default is all_settings.model)
    :type model: str
    :param verbose: Whether to print verbose output (default is True)
    :type verbose: bool
    :param no_index: Whether to disable automatic full git indexation of the project (default is False)
    :type no_index: bool
    :return: The generated AI suggestions as a string
    :rtype: str
    '''
    repo = Repo(git_directory)
    if no_index:
        diff_text = repo.git.diff('--cached', unified=3)
    else:
        diff_text = repo.git.diff(unified=3)
    
    suggestions_prompt[1]['content'] = Template(suggestions_prompt[1 if suggestions_prompt[1]['role'] == 'user' else 0]['content']).substitute({'diff': diff_text})

    if verbose:
        print('Generating AI suggestions...')
    return chat(
        model=model,
        messages=suggestions_prompt
    )['message']['content'].strip()

if __name__ == '__main__':
    output = tui()
    main(modification_types=output[0], overall_description=output[1], no_index=output[2])