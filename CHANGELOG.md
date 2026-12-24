## [%new_version] - %date

### Added
- The `TERMINAL_COLORS` constant dictionary in `constants.py`, storing terminal RGB colors like the pink path color, so colors can be tweaked in one place in the future. 
- The `return_repo_url` helper function in `setup.py`, returning the GitHub repository URL without the `https://github.com/` prefix, or `None` if no repo URL is provided, replacing the two inline expressions. 
- `--change TYPE DESCRIPTION` a new repeatable option to the `change` command, with the `ModificationAction` argparse class, for providing complete modifications (a type `a`, `c` or `f` with its description) directly from the CLI; `-c, --changes` is now mutually exclusive with it and remains the interactive option. 
- The `_confirm_before_commit` helper function in `change.py`, performing a final confirmation before committing by showing the commit message in the text editor and evaluating the entered answer, controlled by the `--confirm` / `--no-confirm` CLI flags and the `confirm_before_commit` user setting. 
- Introduced a `dev` optional dependency group with `pytest>=8.0` and `[tool.pytest.ini_options]` test discovery config to `pyproject.toml`, and added the missing trailing newline at the end of the file. 

### Changed
- Upgraded the ollama availability check from just a check if ollama is installed on PATH to a service online and available by introduced functions `get_ollama_host()` and `is_ollama_running(host: str)`. 
- All hardcoded pink path colors `[255, 105, 180]` in `core.py`, `setup.py` and `ui/cli.py` (archive path, GitHub release URL, social media post path, log file path, PyPI release URL, version banner URL and settings file path) to use `TERMINAL_COLORS['path']` from `constants.py`. 
- The abort output in `setup.py` when the chosen project directory already exists to display the chosen path in the path color between red `The chosen path:` and ` already exists!` texts, instead of just logging `Aborting setup...`. 
- The `tui` function in `setup.py` to not capitalize the first letter of the chosen program name anymore, instead printing an orange warning with a blue reason if the name starts with an uppercase letter, since it's an unstandard practice for python packages. 
- The unused `post` import from the `requests` imports in `core.py`, removed since it wasn't used anymore. 
- The `bool_answer` function in `etf.py` to also accept the string answers `'0'` and `'1'`, in addition to the existing `y`, `n`, `yes`, `no` and integer `0` / `1`. 
- `Packer` to wrap the PyPI package upload in `core.py` with exception handling, logging the error and reverting changes instead of returning an error message. 
- The `Deleting uploaded copy...` step in `core.py` to print in green and catch exceptions from `delete_upload`, logging the failure. 
- `delete_upload` in `et.py` to raise on failure (dict return type, `raise_for_status`, JSON content-type check) instead of returning an error string. 
- `create_gofile_folder` in `et.py` to call `raise_for_status` on each GoFile API request and parse responses only after checking status. 
- `report_error` in `exceptions.py` to raise on failure and wrapped the caller to show the error and manual prompt, continuing to the GitHub issue/email prompt instead of returning False. 
- `is_ollama_running` in `initialization.py` to raise `HTTPError` on failure and compute `ollama_available` with try/except, so connection errors are handled at the caller. 
- `upload_package` in `utils.py` to raise on failure (ValueError for no distribution files, propagates HTTPError) instead of returning error strings for `NonInteractive` and `HTTPError`. 

### Fixed
- `tqdm` dependency spelling mistake in the `pyproject.toml`, from `tdqm` to `tqdm`. 
- Log level of the `Aborting setup...` message in `setup.py` from 30 [WARNING] to 40 [ERROR], since aborting the setup is an error level event. 

---

## [0.28.0] - 2026-10-27

### Added
- [9cbef2d] Terminate any ongoing processes to the `Packer.revert_changes` method using the newly acquired handles to the processes by terminating them before cleaning up the environment. 
- [a913370] Instructions on `revert_changes()` manual documentation for terminates ongoing compilation, package-building, or PyInstaller processes. 
- [e2c72e6] `skip_pypi_prompt` option to skip Packer prompt for publishing to PyPI through GitHub actions. 
- [95831ff] All doctypes that were missing for simpler or less used modules. 
- [95831ff] `__all__` to all modules that were missing them for an easier understandable public API. 
- `initialization.py` a new module for the heavy boot-up actions that were previously in `config.py` to make accessing parts of the python package faster, like the CLI. 
- [95831ff] `constants.py` a new module to organize and store various constant values, like colors, to make modifications easier in the future. 
- [95831ff] `arguments.py` a new module to make the CLI faster containing the blueprint and all completer functions for a speedy CLI auto-complete response time. 
- [8d27bba] Cleanup of generated build directory (`build`) in the `revert_changes` method.

### Changed
- [9cbef2d] `Packer._Popen` method to create and start the process outside the thread but at method call place and return not only the done event, but also the handle to that process. 
- [3b74330] `__init__.py` to the semi-new standart for lazy importing. 
- [95831ff] Simplified `change` module's code to be more readable and do less unnecessary actions, including the `main`, `tui` and `generate_suggestions` functions. 
- [95831ff] Existing doctype and `__all__` public API variables in existing modules to be more accurate to the current state of the project. 
- [95831ff] Cleaned up imports across the project. 
- [95831ff] Reorganized `config.py` to make it much easier to read. 
- [95831ff] Finally moved the 2 basic functions that were stored in `core.py` to `utils.py` and `initialization.py`. 
- [95831ff] Moved `check_module_conflict` from `setup.py` to `utils.py`. 
- [95831ff] Moved `inherits_signature` from `gui.py` to `et.py`. 
- [ddf0cb6] `revert_changes` method upgraded it's output to be more clear about what it's doing with cleaning up git environment. 
- [0f5d9b3] Rearranged and cleaned up the output of the `revert_changes` method (color and timing). 
- [d5f77b9] Update link to GoFile archive for source archive installation.

### Fixed
- [f0047d1] Table of contents in the README by removing the "Config" and "Extra notes" sections, and adding a "Setup" section under "Configuration". 
- [95831ff] Random small inaccuracies in the change module. 
- [3e34f71] Spelling mistakes in the changelog.---

## [0.27.0] - 2026-09-13

### Added
- [0056648] CLI completion function for settings `--version-font` fonts to give nice-random font selection. 
- [0056648] Documentation for various functions that were missing, most importantly the `Global_exception_handler` is also now documented. 
- [689559d] `trigger_exit` function in `ege.py` to handle clean GUI exit by triggering `pygame` quit event. 
- [689559d] `compatibility` settings for the GUI users that are on Windows. 
- [2c30382] Doctype for the `_smooth_output` function, so that all of those function have doctype and type notations, so when you inspect `print_and_log` the documentation remains the same.

### Changed
- [5f5e478] Added a `no_index` parameter to the `main()` function in `change.py`, allowing to disable automatic full git indexation of the project (default is False). 
- [0056648] Officially made Packer's `Global_exception_handler` only run in a terminal interface, not when Packer is imported. 
- [0056648] `print_colored_text` function in the `etf.py` module to accept `None` as an option for color, in that case the function doesn't call the `change_color` function. 
- [0056648] Updated all use cases of `print_colored_text` function to not manually check if color is None, but now just simply pass it to the `print_colored_text` function without a separate `print` function call. 
- [0056648] `Global_exception_handler` `update` method to allow accepting `IO queues`, making it easy to plug in an interface after creating the object. 
- [689559d] Removed temporary section in the GUI that mutes `Pygame` warnings. 
- [689559d] Reworked `_refresh_output` function in the GUI to correctly render text, lines are warped by character a new blit is created for each text they are aligned as close to each other as possible on the x axi, in the future font size will be dynamic for y axi alignment as well. 
- [689559d] `_handle_output` to correctly save the end characters if there are any and added an automatic GUI exit if an exit event is received from Packer after a delay. 
- [689559d] `_draw_output` to not allow accepting mouse inputs by clearing the `menu_buttons` list. 
- [689559d] `_send_queue_request` dictionary object structure to not contain the expected output type, since it doesn't ever change based on the question. 
- [689559d] Output window in the GUI to have 2 buttons at the bottom a yes and no whenever a question pops up. 
- [2c30382] `_log_and_output_queue` function doctype and type notations to match it's other similar functions, to be more readable. 
- [bb5a2c9] Update `GoFile` Packer folder share code from the old `bsT5ix` to the new `KtA9pExt`, since `GoFile` had again updated their website and the folder was removed.

### Fixed
- [3e15e4b] Made git still automatically index or stage the `CHANGELOG.md` file regardless of the `--no-index` flag. 
- [0056648] Documentation on the `bool_answer` function in the `etf.py` module. 
- [0056648] `Global_exception_handler` to use provided `IO queues`. 
- [2c30382] Type notation for the `Packer` class variable IO queues, to show that they accept None as a value. 
- [2c30382] Output for missing ollama client in the `Packer` class to not have a random comma after a line, accidental syntax mistake. 
- [2c30382] Output for `GoFile` retrying message to correctly pass values to the function, the level argument was being passed to the color parameter.---

## [0.26.0] - 2026-08-29

### Added
- [a586148] A new safety mechanism for the revert_changes method to only be allowed to run once with threading.Lock for a thread safe system. 
- [59fd3fa] A really rough, early access and kinda bad GUI. 
- [59fd3fa] `format_time` function `et.py` to convert seconds into other units, like the file size one.

### Changed
- [a586148] Cleaned up a few random parts. 
- [a586148] `stderr` to be routed to `stdout` in `_Popen`, to be logged and outputted. 
- [59fd3fa] Added a `Queue` import and modified the `run()` function in `actions.py` to accept two additional optional queues for input and output. 
- [59fd3fa] `_finish_stream` function in `core.py` to only do something if `Packer's` native terminal interface is being used.

### Fixed
- [a586148] `_process_partial_output` function call to actually input the entire text, including the `
` if present. 
- [a586148] Ordering of code execution in `_process_partial_output` to first log the text before clearing the buffer. 
- [a586148] `_Popen` method to actually pass the correct parameter `flush`, instead of `force`. 
- [ec4c691] Change in `Packer.get()` method: Instead of using `self.input.get()`, it now uses `self.input_queue.get()`.---

## [0.25.0] - 2026-08-22

### Added
- [c77e209] `flush` and `end` parameters to `print_bg_colored_text`, they are just passed straight to `print` function. 
- [778e892] Color pallets to config.py, for some nice color combinations that can simply be imported. 
- [778e892] A few more flags to control the newly changed `--version` flag, like `--static`, `--version-font`, `--version-color`. 
- [68b3505] `open_project` parameter to the `setup` function, which opens the project with the text editor defined in your settings after creation. 
- [0ad2664] `_process_partial_output` helper function for `Packer` to do just that, it's called for both output functions `_print_and_log` and `_log_and_output_queue`. 
- [3e19037] A new method `queue_prompt_edit_text` to handle text editing interaction within the input queue. 
- [3e19037] `self.prompt_edit_text` variable which is a dynamic function that is either `self.queue_prompt_edit_text` or `_input_via_text_editor`, based on if `input_queue` is provided. 
- [990e057] `all_settings_status` validation variable to also catch any other exceptions when reading the settings file, like file permissions, invalid JSON and anything else. 
- [77c7aa0] A lot of new settings for the upcoming GUI. 
- [ef74d40] Introduces a new method `_smooth_output` for managing output with smoother rendering when `all_settings.smooth_output` is enabled, it was supposed to already exist when I changed the architecture, my bad.

### Changed
- [3a1d4dd] Prettified by adding a ton of colors in various random output for variables for the most part. 
- [3a1d4dd] `+` character before output the net size change if it's positive. 
- [778e892] Version flag to look much nicer. 
- [778e892] `--version` flag in the `run` command to now just be `--new-version`, `-n` instead of the `--version`, since they were conflicting, which might be confusing. 
- [2ed0780] Updated CLI documentation to include the new global options for version display, static banner, font and color selection. 
- [4389405] The `git` interactions in `change.py` to use the `GitPython` `Repo` object, instead of running commands through `subprocess.run`. 
- [4389405] Output to be colored for warnings and errors using a custom function `print_colored_text` from `packer.custom_modules.etf`. 
- [0ad2664] `_print_and_log` to not handle output queue, since the function won't be called there is a different function responsible for that `_log_and_output_queue`. 
- [3e19037] Replaced `_input_via_text_editor` with `self.prompt_edit_text` in all places for handling version description, title, and potentially other text edits. 
- [3e19037] `_get_queue_input` output type from `Any` to `bool | None`, since that's what `bool_answer` function used in it returns, `None` is only for invalid answers. 
- [990e057] Moved some of the constants or variables containing default and available user choices to `config.py`, so that they can easily be reused in other interfaces along side `all_settings_status`. 
- [990e057] Moved terminal interfaces `all_settings_status` processing and output to happen right after parsing provided arguments in the `cli.py`, instead of after all commands. 
- [990e057] `all_settings_status` variable creation to be a bit more robust in `config.py`. 
- [d30d74b] Long single line imports into multiple lines using parentheses.

### Fixed
- [c77e209] `_Popen` streamed output to actually output by flushing the input buffer. 
- [5b09b80] Replaced the flimsy check for rejecting the GitHub workflow through Packer automatically via the `revert_changes` method to instead check if `Packer` has an attribute `run_id`, no need to check if it's valid just in case the id is 0, if it's present we good. 
- [3a1d4dd] Various `print_and_log` function calls to correctly pass the log level to the parameter instead of passing it to the color parameter. 
- [56363f3] The assets directory place in the README example, instead of at root, but instead it's actually inside the program's folder. 
- [8aa36a2] Changed the import of `input_via_text_editor` to `_input_via_text_editor` to import the internal one from `config.py`, to actually use the settings defined in `Packer` global settings. 
- [0ad2664] Documentation for `_log_and_output_queue` to not just be a copy of `_print_and_log`, since the function doesn't print anything. 
- [6df5595] `_process_partial_output` function to correctly work with the new way that part of code works, had the old namespace when it was refactored into it's own function.---

---

## [0.24.0-1] - 2026-08-15

### Added
- [3cd1f5f] Requirements section in the README. 
- [1712c6c] `$pypi_program_name` as another key available for you release template, also used in the default. 
- [c0f2b33] An `ollama_available` variable to check if Ollama is available on PATH. 
- [c0f2b33] An option to disable all general AI features in packer in global settings in case the user doesn't want to use any of them. 
- [a135d6c] Trusted publishing for Packer releases for PyPI through GitHub actions with publish.yaml, which now handles building and uploading to PyPI safely, old method is still available and Packer still builds the wheel file for the GitHub release. 
- [118ae06] A basic Security policy via Security.md in the project root. 
- [4186f12] Removal of 'build' directory unless excluded in exclusions. 
- [b9e88ab] `git_commit` a helper method to `Packer` to easily make commits by trying signed first and if that fails then unsigned. 
- [b9e88ab] Confirm/cancel prompt for PyPI upload when using GitHub for trusted publishing instead of `Packer`. 
- [b9e88ab] A step: `Yank the uploaded PyPI release` to `MANUAL_REVERT`, just like in the `revert_changes` method of `Packer`. 
- [b9e88ab] `post` index to version numbers. 
- [36ffe0e] Support for keeping the current version when no new version input is provided (empty string) in the `resolve_version` function and its callers in `cli.py`, `tui.py`, and `et.py`. 
- [efbb24c] A method call `_process_environments` to the `revert_changes` method to also reject the pending task on GitHub.

### Changed
- [3cd1f5f] Installation section in README. 
- [3cd1f5f] Usage section in README. 
- [3cd1f5f] Other various sections like features, Honorable mentions in the README. 
- [3cd1f5f] Updated CLI documentation to the latest implementation. 
- [3cd1f5f] Updated project settings documentation to the latest implementation. 
- [3cd1f5f] Removed the typical release template in PROJECT.md, instead the user can check out the default template. 
- [3cd1f5f] Updated Packer settings documentation to the latest implementation. 
- [3cd1f5f] Updated Doctype for Settings object and the module itself config.py to the latest implementation. 
- [3cd1f5f] The name of the archive created by Packer of your software from "$program_name x.y.z.zip" to "$program_name-x.y.z.zip" and saved it as a variable. 
- [3cd1f5f] The default release template's installation section to be much simpler and include PyPI as a another method. 
- [3cd1f5f] Version bump token or the prompt for which version to bump up to from "M, m, p" to "x, y, z". 
- [3cd1f5f] Doctype of the Packer class to the latest implementation. 
- [3cd1f5f] Removed tips section in the default release template RELEASE.md. 
- [3cd1f5f] Updated ROADMAP.md to state that I will try to write it when Packer comes closer to releasing. 
- [3cd1f5f] Added mention of the 3 main interfaces that will be available in Packer later, GUI (pygame), TUI (textual), CLI (primary). 
- [c0f2b33] Rearrange config.py a little around, so it's a little easier to use. 
- [4f8f7a9] All file links in all of the documentation, mostly just README to link to GitHub hosted file location instead of local files, so that other platforms like PyPI can correctly link them. 
- [85b36b9] Removed extra notes section in the README about Packer's integration with GoFile, GitHub, and Nuitka. 
- [6c2f1dd] Replaced the config section with a much more useful setup section, that explains Packer's new project setup. 
- [cb77721] Introduced an environment variable `pypi-production` in the "publish" workflow, which will pause the workflow execution requiring approval before continuing. 
- [b9e88ab] `wait_smooth_output` `Packer` method call for `_Popen` method to be called before setting the wait flag for commands, so they can freely output instead of calling the method inside the _Popen method. 
- [b9e88ab] Moved all kinds of cleaning and post release tasks to happen after prompting the user to revert if necessary, instead of right before it. 
- [b9e88ab] `format_version_text` to handle `post` version index if present and add it if not present. 
- [b9e88ab] `resolve_version` function to correctly bump version with post index in the mix, adds it if missing, not the previous function `format_version_text`, it skips post if it's 0. 
- [b9e88ab] UI implementation of bumping the version to only prompt for a version bump if no post version is present. 
- [efbb24c] `_process_environments` function to be a method of Packer and to also call automatically itself `find_environments` imported function without needing another private method for Packer.

### Fixed
- [e63f601] Made `pypi_api_token` an optional field to the Project class in `src/packer/config.py`. This change makes the field nullable by assigning a default value of `None`. 
- [ad87fb6] Project size comparison has been reversed in `print_and_log` function calls for both project and new versions sizes. 
- Extraction of latest changelog by replacing end point with `full_changelog.find(
- [ee611b6] Changelog adding git hashes logic to use a helper function `_insert_hash_into_category` with pattern matching instead of the previous fragile approach. 
- [e968d2a] Moved the block of code for removing the build directory from the projects directory to post clean up. 
- [70d7c0c] Instead of calling .json method on the requests module, now it gets called on the response instead. f'---')` instead of `full_changelog.find(f'## [{old_version_text}]') - 7`, to not rely on `old_version_text`. 

---

## [0.23.0] - 2026-08-07

### Added
- [9495cd6] `track_model_pull` function to be able to easily track installing models in any interface in cli.py it uses the `TqdmProgressRenderer`. 
- [416eb92] A check before creating the Packer object to check if the ollama client is available on PATH. 
- [9bc0e18] `pypi` integration with `build` and `twine` to build the python package and upload it respectively. 
- [63f0ffc] A fallback for when output data text dict is malformed in that case just print out the problem.

### Changed
- [a2590f0] Hardened blank line filtering by adding a list variable `pending_blank_lines` to manage extra blank lines between sections in the changelog. 
- [dc206c5] Ollama models suggestion to filter out any models that don't have completion in their capabilities metadata, like text embedded models, also to sort by size and choose mistral if possible otherwise the smallest available. 
- [9495cd6] The `print_list` function in `src/packer/custom_modules/etf.py` now accepts optional RGB color for text, index number color. 
- [639f317] Packer to use pytest for internal functionality testing, for better future development of Packer. 
- [d8c09e8] `print_and_log` internal functions to allow partial line coloring while retaining only full lines in the log, by utilizing an internal buffer `self.print_message_parts`. 
- [d8c09e8] Documentation for internal `print_and_log` functions to have the same doctype copied over for simplicity, IDE support and clear intent. 
- [d8c09e8] TUI run project choice to also check for an IndexError, in case the user provided an index that isn't listed, not just the name of the project. 
- [6589965] Renamed project name from "packer" to "packer-release" in pyproject.toml for in the future you will be able to install this project from pypi using a package manager like pip, this name change only applies to pypi, project's official name is still packer. 
- [9bc0e18] Some output to report when uploading begins on GitHub assets. 
- [9bc0e18] `run` function in actions.py to be much simpler to use `model_dump` method with kwargs for the `Packer's` constructor. 
- [b593dbb] The output of the error if ollama isn't on PATH to have spaces to look nicer. 
- [00cb5a9] Python package wheel build waiting and uploading to GitHub release assets to happen before pyinstaller and nuitka.

### Fixed
- [3626a68] Type notation for a cycle object to use Iterable instead of runtime cycle object. 
- [f104a51] Build script `pyproject.toml` to correctly package the assets to also include everything inside the assets folder, not just the top directory, but everything recursively. 
- [639f317] Corrected the filtering logic to be a bit more robust, tests had failed. 
- [d8c09e8] Instances of waiting for smooth_output to finish before printing to the terminal in normal mode to utilize a general function `self.wait_smooth_output` instead of just calling the join method `self.buffer_queue.join`, which fails if smooth_output is disabled. 
- [6589965] Move Git repo initialization in Packer's constructor to happen after changing CWD if needed. 
- [05c45ce] Renamed `folder_id` to `gofile_folder_id` parameter in the constructor of Packer class, to be simpler and use the same naming scheme as saved project settings keys. 
- [b593dbb] The check if ollama isn't on path to correctly evaluate first whether we need to check if any prompts are provided and if so check if ollama is available on PATH. 
- [63f0ffc] `main.spec` by adding `copy_metadata("twine")` to `datas` to correctly bundle all necessary data for twine. 
- [63f0ffc] Output handling for GoFile errors, arguments were incorrectly passed. 
- [e3cbea1] Another argument passing error in GoFile error output log level was passed instead of a color. 
- [804d9a6] Build python package wheel upload to pypi to find the correct file. 
- [804d9a6] Addition of a `wait` parameter in `revert_changes`, `_exit` methods, and `_wait_smooth_output` function to control whether they wait for smooth output before exiting or not, in case of failure in the output the software might wait forever. 
- [00cb5a9] Built python package wheel upload to GitHub release assets by correctly formulating a full path. 
- [00cb5a9] To wait until all output has finished outputting before returning the revert_changes method in case output follows straight after. 
- [b145d87] Minor syntax mistakes regarding python package built wheel upload to GitHub release assets.

---

## [0.22.0] - 2026-07-25

### Added
- [6f00753] A new method call `self.buffer_queue.join()` at the end the `run` method to ensure waiting for the output to finish before returning and possibly exiting. 
- [ea25344] Setup for user settings if the file is missing in `config.py`, by prompting for the 3 required settings with also searching for available and offering Packer defaults as an option as well. 
- [ea25344] Proper Invalid settings output, instead of triggering an exception now Packer displays the problematic setting with the type of problem and a message attached in a nice colorful clean output. 
- [1e358db] Colors to a lot of the output. 
- [cd8f578] Introduced a new settings `stream_background_color` in the global settings for configuring streamed commands output background color. 
- [cd8f578] The ability to skip `interactive debugger` in the exception handler with a keyboard interrupt (ctrl+c), *no need to answer in that case*. 
- [4b531b8] Dynamically fetch licenses from GitHub for autocomplete in the CLI using the rest API. 
- [daf18ee] `actions.py` a new module for storing actions the user can choose to do in any of the provided interfaces, like CLI, TUI and in the future a GUI and a proper TUI with textual or some other fancy TUI library. 
- [113ec8a] A function `_filter_empty_changelog_sections` to remove empty sections from changelog.

### Changed
- [ea25344] `text editor`, `wait flag` and `model` user settings to be mandatory set, since the user might not be using or installing Packer defaults. 
- [1e358db] Default value handling for the text editor and AI model to display the first found option, for text editors this is enhanced since it looks for a few presets. 
- [1e358db] Settings saving to have nice indentation and mention automatic error reporting with a path to the settings file. 
- [cd8f578] All background color printing functionality in `etf.py` to be less rigid, more modular and simpler to use. 
- [cd8f578] Terminal clearing logic to instead of only check at the constructor the terminal size to determine the amount of lines to clear, but instead each time it prints them making it possible to adjust the terminal size while the stream is going without any visual artifacts. 
- [daf18ee] Removed the `old_version` parameter from `Packer` constructor, since `Packer` can just get it himself dymanicly during boot up. 
- [daf18ee] Completely changed `main.py` to be much leaner and not so mixed up with the terminal interfaces or any interfaces for that matter, instead it just runs 2 functions `tui` and `cli`, the 2 interfaces and in the future the gui interface as well, possibly by main, possibly by cli via a flag. 
- [daf18ee] `CLI` and `TUI` to use the only action stored in `actions.py` for now `run` which just runs the main `Packer` class on whatever project chosen that is saved in packer configs. 
- [daf18ee] `TUI` now also includes the prompt for a new version prompt which allows the TUI instead of returning values, but run actions himself. 
- [a395d7f] Moved all terminal like interface logic for prompting or outputting missing settings in the cli.py module instead of config.py, so that the info can be injected into any interface, only downside of this approach is the forced default settings in case of any problem to them like missing values or validation problems, might change in the future. 
- [a395d7f] The forced settings to be enforced in a softer way instead of the setting pydantic object outright having no default value for the 3 settings, it does, but config.py looks if the user has provided these settings if not add them as a status that any interface can use to display and prompt for the missing settings. 
- [a395d7f] Reworked the logic around settings to validate and check and use fallbacks or defaults to complete defaults settings in config.py in case of any problems. 
- [ed9dd7b] Moved the Gofile user token and folder ID input and storage logic to be conditionally executed based on the presence of the Gofile user token. 
- [ed9dd7b] Only prompts for the GoFile code if the user token was provided. 
- [113ec8a] `revert_changes` method to first wait for all output to output before running (trying to output anything).

---

## [0.21.0] - 2026-07-17

### Added
- [16f98aa] Various documentation updates to reflect new features and options in the project configuration. 
- [16f98aa] `--ai-suggestions` parameter to the `CLI` for disabling AI suggestions in the `change` command. 
- [7b4af00] Optional file path parameter for text editor input function to use existing files, if None it wil act as before and create it's own temporary file. 
- [d3a7d56] Streaming to GitHub assets and GoFile uploads. 
- [f15bb84] Option to skip AI suggestions via keyboard interrupts (ctrl+c). 
- [f15bb84] `Packer` class now creates a project specific cache dir to allow running multiple instances. 
- [feff634] Threading for smooth output to allow the program to run at near full speed instead of creating artificial slow down for looks, also dynamic speed is possible with this approach.

### Changed
- [16f98aa] The latest parameters of `Packer`, like, `check_todo`, `todo_rel_path`, `list_start_identifier`, and `list_end_identifier` have been moved to `Project` class in config.py, Packer just references them from there. This change was made to be able to have settings validation. 
- [16f98aa] TODO in `setup.py` to have sections for all entries, like before committing, before release and so on. This will help in organizing the setup process and ensuring that all necessary steps are completed before committing or releasing the package, Packer also checks these by default. 
- [7b4af00] `main` function in `change.py` now accepts `text_editor` and `wait_flag` parameters. 
- [7b4af00] `input_via_text_editor` function in `config.py` now delegates to the module-level function with additional parameters. 
- [70bd993] Simplified and sped up the logic for waiting the buffer to be processed and emptied. 
- [3f21cd7] The `format_size` function to handle negative size values.

### Fixed
- [16f98aa] Release notes template to use program name variable instead of hardcoded 'packer' and 'packer.exe'. 
- [7b4af00] Proper handling of temporary files in text editor input, ensuring cleanup when not using existing files. 
- [7b4af00] Correct passing of wait flag to text editor commands when specified. 
- [3923266] Changed the smooth output threading `Queue` object to be one of the queue modules instead of Multiprocessing. 
- [6a29654] `"versions size"` to `"version size"` key of the metadata.json to actually check and compare to last version's size. 
- [7120d68] Waiting for the printing to finish before prompting for anything through stdin. 
- [b392cf1] Added a wait condition before streaming compile or bundling commands via `_Popen`. 
- [b392cf1] The upload_asset_from_memory method now uses `path.getsize(file_path)` instead of `path.getsize(f)` to get file size in the _upload_github_asset function.

---

## [0.20.0] - 2026-07-13

### Added
- [77826a0] `format_size` function in `et` to able to easily format bytes into a string version of other sizes, like KiB, MiB and so on up to TiB. 
- [84dda6b] New configuration settings for cache and log size thresholds, along with auto-clear flags for both. The auto clearing runs after a release process in the run method of the `Packer` class. Thresholds are also displayed, but don't automatically clear in the CLI `-p` flag. 
- [84dda6b] Saving the software archive version size in `metadata.json` to be able to compare in the next `run` method execution for the change in size. 
- [9ae426b] An interactive debugger in the `Global_exception_handler`, if the user wants to try launching a post-mortem session to explore the problem further. 
- [9ae426b] The CLI `--no-ai` flag to the `change` command. If specified disables AI summaries for the change command. 
- [1cfa4f0] `input_queue` and `output_queue` to the `Global_exception_handler` to be able to use it easily in other interfaces as well, like a GUI and so on. 
- [9d8febb] Functionality to check for TODO lists before committing/packing, with configurable paths and identifiers. 
- [a0e5863] `description_prompt_kwargs` and `title_prompt_kwargs` configuration options to the Project model with default empty dict and specific options for title prompt. 
- [7bf8edc] New configuration option `suggestions_prompt` for customizing AI suggestion prompts. 
- [7bf8edc] Text editor integration for input handling across the application.

### Changed
- [77826a0] `-p` flag in the CLI to also display the size of the item whether it's a file or a folder. Also made the path's relative to Home to shorten them. 
- [84dda6b] `CLI` `-p` flag output to be colorful for the thresholds and also added `metadata.json` as one of the file paths. 
- [1cfa4f0] Updated `Global_exception_handler` to dynamically handle all std IO actions, like printing and requesting input to use queue if provided. 
- [1cfa4f0] `prompt_user` to `simple_prompt` to simplify the code, since the prompts in the program are simple. 
- [a0e5863] Moved `options` with temperature and word limitations to the kwargs, of `Project` settings, so they are more configurable. 
- [7bf8edc] Refactored the text editor interaction logic in `change.py` to use a centralized `_input_via_text_editor` function instead of manually handling temporary files. 
- [7bf8edc] Simplified text editor usage by removing `which()` checks and direct path resolution.

### Fixed
- [ca30feb] List parsing logic to use `len(list_start_identifier)` instead of hardcoded offset `17` for extracting task lists, improving robustness when the identifier length changes.

---

## [0.19.0] - 2026-07-08

### Added
- [6211d70] A new step to verify that the release exists before uploading artifacts. 
- [27fc292] Error handling with try-except block to catch KeyError when accessing projects dictionary, improving robustness of project selection. 
- [091fcef] Cryptography dependency and implemented encryption/decryption functionality for projects.json file to secure sensitive data like tokens. 
- [8742357] Refactored project configurations handling into a `_Projects_configurations_manager` class to improve architecture, including logic to get the config, setting it and an easy function `get_w_tui`. 
- [b83adfa] Smooth output settings (smooth_output, smooth_output_speed) to control delayed text printing. 
- [0c605b2] Streaming output functionality for description and title generation, allowing real-time display of AI responses.

### Changed
- [091fcef] Notification-related logic so it now lives in the shared configuration layer instead of the older utility path. 
- [091fcef] The import/merge behavior so imported project and settings data are applied more directly to the active configuration. 
- [091fcef] The setup flow to offer more flexible prompts and safer default handling for optional details. 
- [091fcef] Project configuration loading so encrypted project files are handled differently from plain JSON files. 
- [8742357] All usages of `projects_configurations` to use the new manager's methods (`get()` and `get_w_tui()`) instead of direct dictionary access, ensuring proper handling of encrypted files and password validation. 
- [8742357] The TUI logic to use the new configuration manager for project selection and configuration updates, ensuring consistent access patterns across the application. 
- [b83adfa] `cinematic_dialogue` function to `print_with_delay` and simplified it significantly. 
- [c7b0700] Stream_output calls to extract and pass chunk.message.content directly instead of the entire chunk object for both version description and version title generation flows. 
- [78a3cd9] Renamed `self.stream_output` to `self.stream_output_chunk` and for the 2 other helper functions the same and updated all references to use the new naming convention. 
- [78a3cd9] Added initial chunk handling to remove leading whitespace.

### Fixed
- [091fcef] Project data persistence so existing saved projects are merged and written more reliably. 
- [091fcef] Setup handling for empty or missing values so the flow behaves more gracefully. 
- [c7b0700] Increased smooth_output_speed from 0.01 to 0.005 in settings configuration. 
- [504f4d7] Added flush=True parameter to print and print_colored_text calls in _stream_print method to ensure immediate output flushing. 
- [78a3cd9] Version title generation by added the stream parameter to it as well, instead of just for the version description, *I forgot*. 
- [d470e12] Added logic to collect and store the first chunk of stream output for both version description and version title generation.

---

## [0.18.0] - 2026-07-07

### Added
- [bf77fa4] `Global_exception_handler` to `__all__` in `src/packer/__init__.py` to expose the exception handler module. 
- [bf77fa4] `global_exception_handler` function to a `Global_exception_handler` class to be able to set it up with the necessary data and run it with it's predefined actions. 
- [eec6e8b] Warning filter to ignore AVX2 capability warnings from pygame. 
- [3d3a76b] Functionality to calculate and display project size in MiB, including tracking size changes in metadata. 
- [6c1a113] A new "Demos" section to the README with links to three YouTube demonstration videos showing different aspects of the tool's usage. 
- [78d20d2] Exclusion functionality to `get_folder_size` function to exclude all patterns in the .gitignore just like the `tree` function does when generating the integrity file. 
- [78d20d2] New version size, by checking the archive's size. 
- [d89627d] 'tree' function to __init__.py exports and imported it from packer.custom_modules.et. 
- [8aae214] `simple_prompt_retries` to add retry logic for user input prompts, instead of immediately assuming False.

### Changed
- [bf77fa4] All use cases and modules to import from config.py the handler which is imported from exceptions.py and just set up and configured in config.py. 
- [bf77fa4] `setup.py` to not create `exceptions.py`, but instead if the user wants to use the same style as `Packer`, they can just import it from `Packer`. 
- [af45dea] Enhanced version output (CLI --version) display by adding a decorative ASCII art header with project information (author name, URL, license) using textwrap.dedent for proper formatting. 
- [8ce6d97] Removed `program_name` configuration field from `Project` model and related code, replacing it with dynamic extraction from `project_path`. 
- [b355d63] The logging message from "Generating social media post text..." to "Generating release notes..." in the packer core functionality. 
- [b25e320] The print_and_log calls for description and version title to include a color code [144, 213, 255] for better visual distinction in the terminal output.

### Fixed
- [9daf7ab] Actually wrote the logic for setting the volume of the notification sound based on the user's settings. 
- [8ce6d97] `print_and_log` function call for the git directory not being clean to correctly pass the color and then the log level!. 
- [6e8c475] Changed the project size output message from just showing the size to "Full project size: {size} MiB" for better clarity. 
- [62c7a8e] Metadata to be sorted and use the same approach as the `projects.json` file having each projects it's own metadata via their local path as a key. 
- [d2be477] Changed log message from "Waiting for Github to process the release..." to "Waiting for Github to process the push..." to better reflect the actual operation being performed. 
- [d89627d] Output of the new version's size to be rounded to just 2 digits after comma. 
- [1b5d9ca] `bool_answer` to check if the given answer is None, if so return immediately. 
- [d3a056f] F: Removed redundant while loop that was repeatedly prompting for user input until a non-empty answer was provided, simplifying the input handling logic to only request input once. 
- [a18e7df] Metadata file writing by explicitly passing the file handle to the dump function instead of crashing. 
- [578486b] Changed file opening mode from read-only to write-only when saving metadata to ensure proper file handling and prevent potential read/write conflicts.

---

## [0.17.0] - 2026-07-04

### Added
- [5566536] A new `use_pyinstaller` parameter to control whether PyInstaller-related files and build processes are generated. 
- desktop notifications for the a new release and packer errors, icon included. 
- [ae6649b] A new `desktop_notifications` setting to enable/disable desktop notifications for important events like release creation or errors. 
- [ae6649b] Documentation for the new setting in both the python docstring and `SETTINGS.md`. 
- [0ec1c4e] An .ico icon file for windows build. 
- [4818a68] Command-line argument completion on unix style systems with `argcomplete`, which easily works along `argparse`. 
- [bf602e6] A confirmation prompt before deleting all Packer related data when no specific action flags are provided. 
- [c879d0e] More autocomplete options to the CLI, especially suggesting values for some flags, like choosing a project from Packer know projects. 
- [9cb3ccf] Notification sounds to notifications via `pygame` in the future, there are also plans to use it to create a `GUI`. 
- [cb13c1a] New configuration option `notification_volume` to control the volume level of desktop notification sounds [4e224e6]

### Changed
- all `print_and_log` function calls to use correct log levels for problems it's higher, otherwise the default 20/[INFO] is used. 
- [0ec1c4e] `main.spec` to use the .ico file for building the program on Windows. 
- [c879d0e] Moved `user_documents_dir()` to `paths.py`, so both `cli.py` and `setup.py` can both import it instead of them calling the function twice. 
- [9cb3ccf] Documentation for settings both user and project to use `or`, instead of `|` to show the different types of data acceptable for that setting [5999764]

### Fixed
- [bdc3dcb] Overly aggressive message filtering removing unnecessary prefixes to modification message in change.py. 
- [b66fdc2] Added pygame dependency to the project's dependencies list.

---

## [0.16.0] - 2026-06-30

### Added
- [4b8612a] Implemented optional GitHub authentication using PAT (Personal Access Token) for pushing to remote repositories. 
- [e16a805] Reference to the `MANUAL_REVERT.md` file has been added to the README. 
- [c0431d7] A docstring for the `find_user_project` function in `src/packer/config.py` explaining its purpose and return type.

### Changed
- [4b8612a] Updated `CLI` documentation, mentioning the new commands, like change that weren't described before and so on. 
- [4b8612a] Enhanced the TUI (Text User Interface) to collect license type and GitHub authentication preferences from users. 
- [4b8612a] Updated CLI argument parsing to include new flags for license selection and GitHub authentication. 
- [4b8612a] GitHub license fetching to handle incorrect license types and just run better. 
- [4b8612a] `TUI` to update the `GoFile` code by using normal indexing, instead of reverse indexing. 
- [b293274] Use case of `print_colored_text` functions to optionally use colored text or regular print based on whether a color is provided, with a default argument as None, instead of arbitrarily outputting white text. 
- [b293274] PyInstaller execution to stream output line-by-line instead of capturing all output at once in `setup`. 
- [dcff896] Add exclusion for video format files: `*.mp4`, `*.mov`, `*.avi`, `*.mkv` in `.gitignore`. 
- [133b3b6] Updated TUI project creation flow to improve user prompts and other various output. 
- [125fb19] Updated the prompt message for Github personal access token to include additional information about required permissions, specifically mentioning "contents and workflows (all read and write)" and "extra optional permissions" for authentication using PAT.

### Fixed
- [5c88d29] License text replacement logic in setup.py by chaining replace() calls instead of separate operations that didn't even save the results. 
- [5c88d29] CLI `setup` command's argument passing in cli.py to use unpacking operator (*) for setup function call. 
- [e260162] Introduced platform check for 'win32' before importing termios module. 
- [7379ad2] Unction `tui` signature change: list[str] return type instead of tuple[str]. 
- [c0431d7] `change` `CLI` commands output for not finding a path to output your guess instead of the search result. 
- [926232f] Changed project_path from string to string conversion when accessing projects_configurations dictionary to ensure proper key lookup. 
- [f89007d] Changed git branch checkout from 'master' to 'development' in the Packer class.

---

## [0.15.0] - 2026-06-27

### Added
- [dc8938e] a setting to disable and or enable automatic error report via the internet using formspree.io. 
- [dc8938e] Documentation for the new settings in it's dedicated file `SETTINGS.md`. 
- [9598543] Introduced error handling and retry mechanism when publishing a GitHub release. 
- [5381336] `find_user_project` function to the config to able to more easily search for a project saved by packer using only it's name, instead of a full path. 
- [5381336] `change` command to the CLI to be able to launch the `change` module of `Packer` without needing to import it on any of your projects with `Packer` settings being respected. 
- [facdb3b] Documentation for doing manual operation that the `revert_changes` method of `Packer` executes in case it fails catastrophically. 
- [1e88c1e] Parameter to the `setup` function `license_type`, where you can specify a standart license that will be fetched from GitHub with the option to skip it and create your own later. 
- [1e88c1e] Local installation of the new project in editable mode for `setup` via `pip install -e .`.

### Changed
- [dc8938e] Output of the `global_exception_handler` to be cleaner. 
- [dc8938e] Removed `parse_issue.py`, since there are no archives anymore and all error reports are a single json, so to output it cleanly print it out with `pprint.pprint` or use some already ready solutions to easily view json from a dashboard or mail. 
- [dc8938e] Removed imports from the no more `parse_issue` module from the root `__init__.py` from the public API. 
- [f5e0aa5] Added `bullet_summary_prompt`, `high_level_summary_prompt`, and `model` parameters to the `main` function in `change.py` to not be completely reliant on `Packer`. 
- [f5e0aa5] User written message clean up to be a bit more logical first remove excess the updated first character or add a "." if needed. 
- [5381336] `tui` function in `change.py` to be able to pass all input that it requests and then the tui only prompts for the missing data and returns all data in a tuple, so it's easily usable in the CLI and TUI. 
- [1e88c1e] Project settings documentation to be much better and clearer, like clarifying that project-specific settings are stored in `projects.json` instead of `settings.json`. 
- [1e88c1e] `PyInstaller` verification and automatic running to be much smoother in case it fails it is copied to the user's download directory for inspection and the setup process can keep going on. 
- [1e88c1e] `pip_install` install function it `utils.py` to actually function correctly, not installing twice and as such, *I think I might have been on something when writing it*.

### Fixed
- [dc8938e] Mistakes in the `CHANGELOG`, created by `change.py`, I will look more into this and hopefully find the reason soon and fix them, report if you know anything. 
- [1e88c1e] Various code mistakes to correctly create a new project using the `setup` function, like saving manually the version as a string at the moment instead of calling a non-existent function.

---

## [0.14.1] - 2026-06-25

### Added
- [b947c7a] automatic error report via the internet using formspree.io API. 
- [e6a7b22] Clean fallback methods of reporting errors like opening user's default email client with already filled out data, user just needs to hit send or opening a GitHub issue creation.

### Changed
- [e6a7b22] `global_exception_handler` to not create an archive with an error report and the associated log, but instead just an error report with the log pasted in. 
- [e6a7b22] Automatic error reporting to be cleaner and handle any foreseeable problems that I saw.

### Fixed
- [8c6b953] Added formatting change: `str()` function is used to convert the timestamp into a string format in the error report.

---

## [0.14.0] - 2026-06-24

### Added
- [b3653ff] Update in README.md: Email for suggestions and bugs is now [emilspro888@gmail.com] (previously GitHub repository only). 
- [164c53a] check for the existence of a '.spec' file to run PyInstaller, enabling it only when needed, meaning Pyinstaller is optional, delete the `.spec` file to disable it. 
- [a28a2b7] `GoFile code` to the `TUI` in `setup` to be prompted if not provided. 
- [618d464] `platformdirs` module to `pyproject.toml` file dependencies of newly created projects by `setup`. 
- [6af4fad] `pip_install` function was added in utils and used in setup to install the platformdirs package for a newly created project. 
- [73f8976] Introduced an optional setting in the user settings to optionally choose the echo char for the `getpass` method by default it's still None, which is disabled echo. 
- [eff707a] Functionality to allow user input for additional packages to install during setup, using `setup.py`. 
- [65cdd11] setting to copy the GitHub release URL to the clipboard or just output it by default it copies it. 
- [966dabd] a new setting `open_gitHub_release` which opens the GitHub release URL in the user's default browser new tab or a new window.

### Changed
- [b3653ff] Gave up on writing ROADMAP.md, since I have never wanted to write, possible in the future will create a bot to write it from the `TODO.md`. 
- [04105b3] chosen description and chosen title file extensions to .md, instead of .txt for nicer text editor or IDE support. 
- [254fa7d] Program name to capitalize only it's first letter. 
- [a28a2b7] The `CLI` `setup` command for the setup function is updated to call tui function in `src/packer/ui/cli.py` with passing flags as arguments to it if provided. 
- [a28a2b7] Documentation of `setup` `tui` function to be more accurate. 
- [a28a2b7] Appropriately `tui.py` `setup` function call to use GoFile code if provided otherwise let TUI handle it. 
- [a28a2b7] `setup's` TUI function to allow providing the parameter it will be prompting for to skip them if they already have been gather in other ways, like CLI flags. 
- [1a88703] `gofile_user_token` and `gofile_folder_id` in `src/packer/config.py`, making them optional with default value of None, ensuring Packer can also save configurations as such. 
- [1a88703] GoFile user token and GoFile folder id for the main `Packer` class to have those parameters as optional and now they are checked if they are truthy before trying to upload. 
- [1a88703] All instances of Packer class use case to use the updated parameters and `TUI` to handle correctly allowing fields to be None. 
- [2584e85] `global_exception_handler` in `setup` for new project to use the latest tech `Packer` uses, you can also use Packer to parse those error cleanly. 
- [fc56760] Moved clean up of temporary files to the end of the script right before announcing a successful release in case errors occur during the last moments.

### Fixed
- [a28a2b7] `change.py` to put in a default template "AI didn't generate anything...", if nothing was generated for that change. 
- [fc56760] Paths to the chosen description and chosen version title files by using the already generated ones from the constructor.

---

## [0.13.0] - 2026-06-22

### Added
- [ec039b6] `parse_issue.py`, which nicely parsers or categorizes and optionally also cleanly outputs issues created by packers exception handler or similar type. 
- [13d7170] `global_exception_handler` to copy all possible log files that are associated with all of the error reports in a single file. 
- [a76d5bb] Update GitHub repository settings or other fields, such as temporary description created by Packer as another TODO entry in the newly created project by Packer's `setup`. 
- [08ac0b9] `utils.py` creation for Packer's `setup` as an empty file. 
- [f56df76] new option for `create_go_file_folder` function to include an additional step for updating the folder's public attribute. 
- [4fa243e] `parse_issue`, `print_formatted` to the public API from `packer.parse_issue`.

### Changed
- [13d7170] Utilizes `tempfile.TemporaryDirectory` for creating temporary directories during error report generation, instead of manually handling. 
- [13d7170] Switched to writing actually None or null in json instead of "None". 
- [13d7170] Error report file generation to only occur if an error has occurred and if the file doesn't already exist. 
- [d4c2143] `setup.py` file: The function `main()` now returns `None` when no GitHub repository URL is created, instead of raising an exception. 
- [d4c2143] New addition in the `cli.py` file: Outputting the GitHub repository URL returned by the `setup()` function during CLI execution. 
- [c3a6e14] `--config` output command to `Packer's` `CLI` to use `model_dump`, creating a dictionary and outputting it cleanly with `pprint`, instead of manually formatting a `str`, by casting the `Settings` object to a `str`. 
- [f56df76] `setup` potion of `Packer` to include the Github repo url releases page and the GoFile download url or the short link to the folder in the README creation process. 
- [f56df76] The TODO.md to include entries about updating Github and GoFile and cleaned it up a bit. 
- [f56df76] Appropriately updated the `TUI` to also pass the GoFile code if the folder was created by `Packer`, but you can also pass it yourself. 
- [f56df76] The `CLI` to also appropriately have an option to enter the GoFile code via a flag or just input if not provided. 
- [e47fb59] the opening mode of the log file in `init_logger` function to append if the file already exists, otherwise write, to not overwrite existing logs. 
- [d22dc44] `exception_global_handler` to save the latest log timestamp, instead of it's own. 
- [1f330c3] Parser_issue to add logs as a list ordered in the order they were written, there is also a log timestamp on each error report to match them, but I am not sure it's really needed, since I didn't use it except to check if a log exists.

### Fixed
- [72ccfff] Replaced `log_path.name` with `Path(log_path).name` in the copy function call for log files, using Python's built-in `Path` class. 
- [d4b58b2] The issue parser for printing formatted output to find the log file in the parser issue by it's name, not the full path how it's written in the report, since the path has been stripped in the archive. 
- [5e42aff] Changed the way issues are collected from both download_path and log_dir directories to correctly delete them afterwards. 
- [1f330c3] Introduced a checks to ensure the log file exists before reading its content in `global_exception_handler`. 
- [26a50d7] Refactored `print_formatted` function to manage logs index for iterating through error reports and logs in a more organized manner. 
- [a815573] Refactored reading and formatting of logs in parse_issue function to include the full name starting with `______Start of the log `, instead of the timestamp, looked weird.

---

## [0.12.0] - 2026-06-19

### Added
- [486e103] automatic Github origin URL updating to using a Personal Access Token (PAT) to authenticate. 
- [0608c16] s creation of a new 'development' branch and switch to it before pushing the initial commit to GitHub in `setup` of a new project. 
- [cafeb70] `global_exception_handler` to `main.py` of newly created projects by `setup` to automatic set the `sys.excepthook` to use the exception handler.

### Changed
- [51fdee5] Significantly upgraded the documentation for the configuration module (`config.py`) by adding simple documentation for the 2 pydantic modules and upgraded the main modules documentation. 
- [d41a836] The codebase has moved all functions that could be relevant for many projects to the `et` module. This includes loading and merging settings, normalizing settings keys, and resolving versions, `utils module`, becomes empty for the time being. 
- [d41a836] The default settings JSON file in assets directory has been removed, since the logic for loading global packer settings has changed in `config.py` to rely on the pydantic module, there is no need for 2 copies of the settings. 
- [d41a836] s have been made to the `load_config`, `simple_merge_settings`, and `normalize_settings_keys` functions in the `utils.py` module to import these new functions from the `et` module. 
-  [d5d9928] completely overhauled `etf.py` module to now mostly just contain python objects for manipulating and managing terminal states for immersive UI's and other interfaces, most of these functions came from `et.py`. This overhaul includes documentation for both modules. 
- [d5d9928] Updated all imports in the entire project to utilize both modules `et` and `etf` to handle the new python object locations gracefully. 
- [def6e30] Introduced `projects_file_path` and `settings_file_path` in paths.py. 
- [3483c8a] Overall description or high level summary to write out to the tmp file if AI summary isn't in use. 
- [0608c16] Git branches syncing logic with local git directory and Github to use the native `GitPython` implementation. 
- [cafeb70] Significantly improved and updated the TODO.md file of newly created projects by `setup` to include more preset TODO's and some tips on maximizing the projects layout effectiveness. 
- [cafeb70] Some minor things to make the project cleaner, *like switching to from keyword imports and such*. 
- [2d1fc5c] Dropped requirements file (`requirements.txt`), since it was leaking secrets and is just outdated and not used method of installing this package anyways [d5d9928]

### Fixed
- Mistake in `change.py` to work even without AI summary. 
- [d5d9928] Completely overhauled the `et.py` module to now contain primarily just functions that could be used as general tools for various other packer style projects. 
- [f279ee7] Changed the comment for removing 'dist' directory from a multi-line comment to a single line function call (`rmtree('dist')`) in `setup.py` file of packer project. 
- [5ab04a0] Removed the read_json function which is removed at this point and switched to just reading json using the standart json library. 
- [fe4afe8] Added the overwrite field as an extra return field for the `tui` in the `setup`, for the obvious reasons, before the software would crash, because of a bad design. 
- [b2e8f0e] TUI now returns the GitHub repo URL no matter if the project `setup` was aborted or not. 
- [def6e30] Migrated from using `open()` and `dump()` to `Path.write_text()` with `dumps()` and `loads()` for handling project configuration in tui.py, while fixing the problem with just overwriting the entire projects file every time a new project was added. 
- [3873deb] Removed always unnecessarily updating the projects.json file, instead it only gets updated when actually a new project has been added. 
- [57c4e89] `CLI` `import` command to merge saved projects if there are any and merge settings, also to store or extract the files to the configuration directory tied to the user and the software instead of CWD. 
- [741fa77] Typo in the changelog. 
- [43baaaf] Removed the unknown orphaned changelog entries, they weren't associated with any git commits, so most likely they were accidental duplicates. 
- [ac5b180] Changed the behavior of `pip freeze` command in creating `requirements.txt` file to exclude installation URLs, since they were exposing secrets. 
- [ab456e8] Removed 'requirements.txt' to staging changes for git to not look for it, since it's removed now.

---

## [0.11.0] - 2026-06-16

### Added
- [465c528] `setup` command for the `CLI` to run the `setup` portion of Packer to create a new project, doesn't save it as a configuration mind you. 
- [5ced744] `core.py` to `setup` creation process for keeping all of user created packages main code. 
- [deafd54] `export` command to the CLI, which exports config saved by Packer to an archive, with the option to set a password, `--safe` and the path, `--path` to where. 
- [85024f6] Added an `import` command to the `CLI` to import archives that are the same style as the exported ones. 
- [8f1e377] The function now generates an AI summary of the changes using an ollama model before writing it to a temporary file for user review. 
- [8f1e377] 2 new prompts for generating the AI summaries have been added to `config.py`. 
- [2fbf590] `CLI.md` for documenting various CLI commands and their uses cases as well as flags, more info available for each command using the --help or -h flag. 
- [ea29623] `SETTINGS.md` file to explain and showcase some `Packer` user related settings that aren't related to any specific project.

### Changed
- [465c528] `setup.py` logic for detecting whether the user has provided Github PAT or Github repo URL to be more flexible. 
- [cc401d0] `revert_changes` method of the `Packer` class in `core.py` to handle cases where the user wants to revert after the entire run method has already ran, by cleaning up the git environment and now in a clean way. 
- [5ced744] `main.py` to import `core.py` main code to run in by calling it inside it's own `main` function, so that other parts of the software have access to it as well. 
- [75152a0] `--config` flag for the packer's CLI to look a bit better it's now a list with ": ", separating values with keys with each pair being on it's own line. 
- [482fca0] GoFile upload logic to be more robust, handle SSL verification errors and any other that arise with retry logic and pauses the release process after 3 retries, handles automatic reversion process. 
- [c305428] `upload_gofile_file` function of `Packer` to not check errors on it's own, but simply raise an Exception if one occurs, since Packer already check for these. 
- [f72f99c] `setup` `main` function's doctype to be more accurate to current state and added `ui` folder to it's creation. 
- [8f1e377] Function `main` now accepts additional arguments: wait_flag, modification_types (default is ['c']), ai_summary (default is True), and verbose (default is True). 
- [ecf3e4f] Function `which` is imported and used for finding the executable path of a text editor in the `CLI` module. 
- [2fbf590] completely overhauled the README to use the same kind of structure that the `setup` generates as a README template. 
- [2fbf590] `Project.md` file to also display the new `changelog_git_hash` settings field. 
- [2fbf590] `changes_summary_prompt` to not include a negative prompt to not utilize multi level lists. 
- [ea29623] Modified README.md: Updates the link to the settings documentation from "docs/PROJECT.md" and "docs/CLI.md" to "docs/SETTINGS.md". The new link includes both global Packer settings and project-specific settings, while the old links only covered project-specific settings. 
- [f068cd7] `revert changes` method of the `Packer` class now switches back to development branch, if it had switched to the master branch for git reversion. 
- [c78dc8d] Packer class's `revert_changes` method now accepts an optional parameter `exit` (default: True) to let the developer choose if they will exit them selves later after some clean up.

### Fixed
- [5ced744] `setup`'s `exceptions.py` creation to write out ran \n characters inside the code instead of writing them out as actual new line chars. 
- [c78dc8d] The `revert_changes` function now handles deleting local git tag after updating origin (deleting remote tag) instead of the other way around.

---

## [0.10.0] - 2026-06-14

### Added
- [8655170] `clear` command to clear user affected data by packer, like logs, cache, saves and so on. 
- [65c1af8] `exceptions.py` file creation to a new project's creation via `setup.py`. 
- [65c1af8] Rudimentary version of `config.py` to `setup` new project creation for `global_exception_handler` to work since it grabs the version of the project from there. 
- [48ad94e] `run` command to the `CLI` to able to run the project through just the CLI, without a TUI. 
- [48ad94e] `project_directory` parameter to the `Packer` class to be able to handle all directory changes and logic associated with like the git status command `Packer` itself. 
- [f07b4e8] `edit` command to open `settings.json` and `projects.json` from the `CLI` if wanted. 
- [9eb1001] Display commands for displaying both configurations saved by `Packer` `--config` and `--projects`. For `Packer` settings and for Packer saved projects.

### Changed
- [b2f287b] Moved updating the text editor setting with it's full path to config.py, so everyone(all modules in packer) can benefit from the update. 
- [8655170] Moved cli logic to a dedicated module `cli.py` in `ui` and import it into `main.py` as `tui`. 
- [65c1af8] Moved `exceptions.py` to `assets`, since it's a general purpose function for replacing the global_exception_handler, also won't probably change much. 
- [2c4d428] Moved logic to check whether bundled version functions as intended in `setup.py` to happen before committing, so it doesn't get committed. 
- [2c4d428] Added automatic removal for the `dist/` folder in a newly created project via `setup.py` and switched to an automatic only model, no human evaluation is needed anymore. 
- [b8327eb] Simplified `cli.py` `main` function to just exit at the end of the function, after running all possible commands for simpler architecture. 
- [5616db3] Next versions prepare commit to also utilize the same logic as the chore release commit, *sign it if possible*. 
- [48ad94e] Main class of the entire project `Packer` has been moved to `core.py`, to be available to any module in this project. 
- [48ad94e] `saves` command to not use internal resources and handle cases of first time boot up. 
- [48ad94e] `Packer` classes documentation to be up to date. 
- [c431d3c] `resolve_version` function has been moved to utils, since the same logic for input version str to be evaluated should work the same for `TUI` and `CLI`. 
- [c431d3c] `resolve_version` function to be a little less forgive and more flexible, but also strict. 
- [644a298] `run` command project specification to not be mandatory, if it isn't entered TUI launches. 
- [644a298] `run` commands `-n` `new_versions` parameter to not be mandatory, if missing launches TUI. 
- [9eb1001] Shorthand flags and the log flags for the `run` command to be simpler using the `dest` parameter for correct saving. 
- [9eb1001] All `edit` commands parameters shorthand and normal to be simpler with the `dest` parameter.

### Fixed
- [2c4d428] {} to {{}}, since otherwise they were accidentally being evaluated as f-string variables to inject during runtime. 
- [4f89972] Program exiting after parsing all parameters no matter what, even if there aren't any, a check now has been added.

---

## [0.9.0] - 2026-06-12

### Added
- [49a7212] Version output parameter to the CLI (-v, --version). 
- [f764fdf] A new module etf.py for python objects to help with terminal and various tui handling and configuration. *Module will be expended in the future using functions from et, since et is for more general stuff.*. 
- [056d2ac] `build.yaml` file creation to `setup.py`, with the updated syntax for creating a Windows exe of your program using Github Virtual machines via Github actions. 
- [5ae243e] A user setting for specify the `wait_flag` for GUI text editors and the ability to not use it for terminal based, like `nvim`.

### Changed
- [b28a252] Latest changelog for git releases to use the updated one with git hashes if it's in use. 
- [d5c7e09] `pyproject.toml` configuration to correctly build packer, now it functions with `pip install -e .` and `pip install .`. 
- [ab5feef] All file writing to utilize dedent with '''''' string blocks in `setup.py`, *not gonna lie, I prompted AI to change them*. 
- [f764fdf] Condensed the tui for setup into a function and moved it from tui.py to setup, since tui imports and setup can use it in case user chooses to run the module directly. 
- [f764fdf] Cleaned up the `tui` function in `setup.py` to be more flexible by allowing to create a project without a GitHub repo, just locally. 
- [056d2ac] Updated the `build.yaml` file to not utilize anymore, soon deprecated features, like the old asset uploading and the Node.js version. 
- [056d2ac] Updated all kinds of `setup.py` file creation and writing to use the latest packer tech for new projects, that includes upgrading the README, TODO.md and some other minor things. 
- [55e17fa] Updated documentation standart for `Sequence` object to use the one from `collections.abc`, instead of `typing` to support newer version. User had a problem like so: "TypeError: typing.Sequence[typing.Sequence] is not a generic class". 
- [490a4d3] `simple_merge_settings` to not allow None values for `user_settings`, ensuring the developer writes code with less bugs *hopefully*. 
- [44a9309] `before_commands` and `after_commands` to pre and post hooks, by allowing not only shell commands, but also callable object, like some function. 
- [c4421a0] Text editor path doesn't require to be resolved via shell, instead packer finds the full path using `shutil.which`.

### Fixed
- [516a91f] To utilize a different syntax for Sequence type notations: `Sequence[Sequence[str]]` instead of the old `Sequence[Sequence][str]`, because of the same user reported error. *If still ineffective will change to using a basic tuple*. 
- [2d1d720] The previous fix for the `Sequence` documentation didn't work, so it seems the library is flawed on some python env. in that case I have switched the 2 instances of Sequence using 2 notation to utilize tuples instead with the newer ellipsis syntax. 
- [e0db2f4] Minor mistake in the clean up of `setup's` `tui`, if user enters the GitHub token for creating a Repo on Github, it would crash, because of flawed logic. 
- [573d2d4] Minor mistake in `tui` module's `main` function, when I had moved the `tui` logic for `setup` to `setup.py`, I forgot to extract project directory individually in case user was creating one. 
- [728c7dc] Updated documentation in `config.py` to allow not using prompts, to skip AI generation and the `Sequence` documentation to tuple. 
- [b15e117] If the user settings file is missing it is created now instead of silently failing, by returning None value. 
- [b15e117] Updated flawed configuration merge logic to actually convert all settings to python acceptable and merge them correctly. 
- [c4421a0] Updated user settings loading to not only create the user settings file if missing, but also immediately return an empty dict, since otherwise it would fail and start to work after a restart.

---

## [0.8.0] - 2026-06-08

### Added
- [792ddfb] Git commits now try to be signed and if that fails, because of missing credentials them the commit is signed without.
- [e605790] Git fetching to fetch the Github release created tag to also be available in local git history.
- [f0dc942] Argument parsing for `main` function of packer using the ArgumentParser built-in module.
- [f0dc942] Paths or -p parameter to display all storage paths used by packer in case you want to delete, edit or view any of the files.
- [003e04e] Automatic changelog entry association with appropriate git commits. *Adds shortened git hash to each changelog entry*. 
- [032d98d] A setting to enable or disable automatic changelog entry association with the appropriate git commit, in case the users commits looks different than their changelog entries.

### Changed
- [f8dc718] `change.py` completely to now, also allow multiple changes and in the future AI generation.
- [627d374] Log file location output at the end of the script to contain it's own line.
- [f8dc718] `_just_log` to `_log_and_output_queue` to be able to easier see and if need parse output from packer by other programs, also disables verbosity automatically if using queues.
- [bcdcf75] `Packer` to not add the empty list lines to the template or boilerplate for the next version changelog.
- [eb71821] Packer's `main` function to use a simpler form of the packer's exclusive exception handler and to only assign it after packer's instance has been created.
- [d384590] Removed the date part in changelog additions, it will be replace with short git hash and it will be at the beginning instead of the end. 
- [04b77f6] Changed error report name to only contain the the date part. 
- [33d0797] `change.py` module's `tui` function to lower all changes in case user enters them as capital letters. 
- [33d0797] The name of a created issue to also only contain the date part.

### Fixed
- [f8dc718] `global_exception_handler` to now also handle external errors with grace, by checking if a log exists.
- [3e38e04] `change.py` to add all changes to changelog by updating it's internal changelog whenever it writes down a new entry.
- [792ddfb] `global_exception_handler` to allow weird states by checking if tmp_dir already exists.
- [5f71e1f] Git status via git diff to not show changes, if not git tags are available (like for the first version of a new project).
- [106a577] Minor mistake in the implementation of the git hashes for changelog entries, to write out the updated changelog. 
- [33d0797] Git tag fetching to use the wrapper. 
- [3dd001f] Correctly calculate the location of the start of the latest version's changelog. *But now I see, I could have done it in a much simpler way*.

---

## [0.7.0] - 2026-06-06

### Added
- A prompt at the end of `tui` configuration for a new project whether to open `projects.json` in a text editor.
- `global_exception_handler` to handle any uncaught exceptions, generate a report and create an issue archive.
- An exclusive exception handler for Packer itself to revert changes in case it was running, while the error occurred.
- A way to write your own release notes template using $syntax, a default is available as well.
- Documentation for project settings, how to set them and specific settings structure.

### Changed
- The way `Packer` class checks modified, deleted and added files to use Git instead of utilizing the previous and new integrity.
- `revert_changes` function, starts with `print_and_log`, since every use case was already manually doing it every time and also added to a call in case git didn't successfully commit.
- All user tied paths to be handled in `paths.py` and then just be imported by all parts of the program that needs them.
- Packer version to be stored in `config.py` and them imported by everyone.
- The release notes template to be a bit more standart and also included instructions for builds.

### Fixed
- Git branch logic to update the origin (Github's) version of those branches.
- New version git tag landing on the same as the previous tag, now the tag is explicit attached to the latest commit vai sha.
- Packer version to be a different version identifier than the project being updated.
- `global_exception_handler` to manually cast Path to str, since json tries to serialize it, but doesn't know how to.

---

## [0.6.0] - 2026-06-03

### Added
- settings parameter to Packer that allows more user related settings for controlling Packer behavior, they are optional extra options, by default Packer create's a Settings object with all the mandatory settings to `'None'`, they aren't checked there anyway.
- Option for verbosity via extra optional settings.
- Skip git status setting for skipping the safety check for a clean git directory, mostly for development purposes.
- Automatically suggest an author name, based on the logged in user name.
- Text editor choice to use the user settings if you launch `main` from `change.py`, instead of importing it.
- Optional way to edit the AI generated version description and or version title via the user's preferred text editor.
- The option to set your own version description prompts and or version title prompts for each of your projects.
- The option to run this project without any AI models, by providing `None` value instead of prompts to the constructor.
- Some helper functions to simplify `tui.py`: `check_module_conflict` and `print_list`.
- A helper function for prompting optional settings: `prompt_optional_setting` to reduce code complexity.
- All optional setting setting in the `TUI`, except for AI prompts.
- Input and output to logging.

### Changed
- Logging in `Packer` class to utilize the standart new in `et`.
- `capitalize` function in `et` to just capitalize the letter and not lower the rest of the characters.
- The entire save file architecture to use 2 setting files now instead of a single. One for saving project related settings, metadata, while the other saving Packer across all project, user settings.
- Removed `user_input` function, since it was buns.
- Packer classes default parameter values to use the `Project` classes default generated fields.
- Text for the files that open in the text editor, so it's simpler and more obvious what the user should do.
- Logic to handle differentiating between user and system prompts, assuming user uses only 2 role: user and role: system.
- Cleaned up `tui.py` main function to handle everything much easier.
- All IO interactions with the script, not the file system have been cleaned up a bit more by splitting them into more functions for simplicity.
- All inputs to utilize queues if they are provided.
- `setup` to not have any UI inputs, the only one there that was has been changed to a parameter for the `main` function.
- Git repo initiation for `Packer` to happen once in the constructor.
- Any encountered error's to be logged at the highest level.
- How logging Packer's IO happens, user interactions, surrounded the answer and the question with "" to be easier readable.
- Removed \n character at the start of the error IO for `Packer`.

### Fixed
- Packer implemented default UI to check for other settings, like `after_commands` and so on.
- A mistake in the `verbose` setting.
- Mistake in how the save files were handled in case of missing it, bound to have more error, since it is such a big architectural change.
- Another oversight regarding settings initialization for Packer, since now user interaction isn't necessary.
- Forgot to default the queues to None, since the `main` function in `main.py` uses a list of args approach to passing valus instead of kwargs.
- Fixed the version identifier to the correct version.
- Text editor opening after choosing a generated version description or title, by providing the path as a str instead if Path object.

---

## [0.5.0] - 2026-05-30

### Added
- Project script section to the new project created `pyproject.toml` file with a command to run the project's main file's main function after installing with `pip install -e .`.
- Automatic build file (executable) output validation via simply running it and looking for the correct output: "Hello, world!".
- Automatic git branch handling (Merging, creation and checkout).


### Changed
- `print_and_log` function to also be able to pass the `end` parameter to specify what type of str to attach to the end.
- Cleaned up the release notes to be more high level like the git commit message, by just using that for both.
- Various print function calls to also log and print it in a colorful way the output.
- return value and parameters in the `main` function of `setup.py` to allow not creating a Github repo.
- Added `pyproject.toml` file version identifier automatic updating via the excellent tomlkit module, that will preserve the file's structure.
- Newly created project version by `setup` to 0.0.0 instead of 0.1.0.
- All git interactions to utilize the excellent `GitPython` library.
- `revert_changes` method of `Packer`, since a lot of it's functionality wasn't useful, since it would have been automatically handled by Git anyways.
- `change.py` modules function to only capitalize the First letter and not make the rest of the letter Lower.
- Code location to have the user related stuff, like prompting more towards the beginning.
- Bundling and compilation to start running as soon as possible and print it out in an interactive way only when we are waiting on just that, otherwise it's only logged.
- `Git` add to utilize a whitelist of files to add instead of lazy staging via `git add .`, since it was causing a lot of problems.
- Added output to notify when the program is waiting for bundling and or compilation.
- `Git branch` automation logic to be a bit smarter, to correctly use weird states of the git repository and commit next version code boilerplate and other prep work.

### Fixed
- Mistakes in `setup.py` `main` function code parts for creating a new project's `main.py` and `paths.py` to actually use the user provided software name.
- Removed author from `pyproject.toml` file.
- Git branch deletion, to first switch to the main branch, since it isn't possible to delete the branch currently in use.
- Swapped the place of the code responsible for writing `CHANGELOG.md` new version's boilerplate code to happen after the branch, since otherwise git would discard changes.
- Merging logic to just always prefer "theirs" changes or the development branches version in case of conflict.
- `Git branch` logic and also changed it to run when it's needed, when you are on the development branch, otherwise skip it.

---

## [0.4.0] - 2026-05-27

### Added
- A public API for importing parts of the program.
- `utils` module for utilities and the `load_config` general function for loading and making settings available for the entire project.
- `simple_merge_settings` function to utils for easier standart settings merge.
- `normalize_settings_keys` function to `utils`, it changes whitespace " " to "_", to be able to be usable for python variables.
- Commit_version_summery generation via AI.
- `config.py` for centralized settings access by just import them.

### Changed
- `change.py` to be importable and cleaned it up a bit more to be easier to use, some basic things, like adding parameters and so on.>
- Ollama chat function call structure. nothing output wise changed.
- `load_config` to handle missing user settings, in that case it is None, just like default config.
- Refactored commit message to be easier editable in the future, cleaned it up.
- Settings to now use a Settings object for type and error checking via `pydantic.BaseModel`
- `all_settings` in `main.py` to now rely and use the object to access fields instead of a dict, since then the IDE can catch mistakes and check types
- `tui.py` to utilize the new `config.py`.
- `load_config` in `utils.py` to now check if user settings exists otherwise return None.
- Removed hidden imports from the newly created .spec file in the `setup.py` module.

### Fixed
- The minor mistake for checking if the commit message is generated to liking or not.
- Error not finding the correct project from the name alone, since the user only enters the program name not the entire path.

---

## [0.3.0] - 2026-05-16

### Added
- `ui` folder with for now only a `tui.py` file, in the future there is a plan to create a `gui.py`.
- Git push to `change.py`, since it's better like this, user get's latests and it's fast enough.
- disabled echo for sensitive input via the python's built-in module and function `getpass`.
- `bool_answer` function that determines if a user's answer to a yes/no question is affirmative.
- `simple_prompt` function for much simpler cases of using `prompt_user` function since it was upgraded, for questions with y/n.
- *.github/workflows* tree.
- `build.yaml` file for building an exe for windows release of packer via github actions.
- `before_commands` and `after_commands` parameters to Packer class that execute custom shell commands before and after the git commit step. Commands are run in the repository directory using `sh -c` and are properly logged. This enables flexible automation like running tests, generating files, or deployment scripts at specific points in the release process.
- More correction on commit messages, by capitalizing them and removing trailing characters.
- A clean way to handle exceptions, especially keyboard interrupts.
- `main.spec` file creation and verification via running Pyinstaller for `setup.py`
- New program name safety checking to check if the name is valid for a python project.

### Changed
- Moved `create_go_file_folder` to `et`, since it used by a different module instead of just the main module.
- Moved `stripped_input` to `et`, same reason, used by a different module.
- Moved almost the entire `main` function that was inside `main.py` to `tui.py` as the new main functions there.
- Cleaned up some imports to not have extra unnceccery stuff and or circular imports.
- Reworked and significantly upgraded the `prompt_user` function.
- All `prompt_user` function calls to `simple_prompt` in `main.py`, since the prompts relied on the previous version, which now pretty much acts like `simple_prompt`.
- All necessary `prompt_user` function calls to `simple_prompt`, same reason as previous commit, outdated code.
- 0 and 1 around, instead of 0 being True and 1 being False, it's the opposite now.
- All instances of the name **Packer** to **packer**.
- Compile command to be more optional, moved in the correct spot.
- `setup.py` to also handle keyboardInterrupt exceptions and all other unexpected as well.
- Reorder some steps in `setup.py`
- Removed the redundant prompt for an already existing project creation.
- Cleaned up input in the `tui` module.
- Moved program name as the first input for a project creation and thanks to that there is an option to select a default project creation directory.
- Removed all safety and checks for creating a profile, since it's in `setup` and if the user already had a folder you don't create a new directory to just set settings.

### Fixed
- removed random extra argument for setup.
- Some `user_input` function calls to just `stripped_input`.
- Updated the build.yaml file to use the new python standart for installing dependencies via `pip install -e .`, instead of `pip install -r requirements.txt`.

---

## [0.2.0] - 2026-05-07

### Added
- A safety check for uncommit git directory.
- option to add .gitignore exclusions to packer's exclusions.
- change.py to be able to quickly and easily add changes to your project.
- paths.py to be able to easily get paths to important packer files and directories cleanly and easily.
- A new way to log using the python's built-in logging module.
- A clean format version text function as per my preferred standart.
- Some extra simple safety checks.
- `setup.py` a function to create and setup a project in packer's format.
- an MIT license.
- A way to run setup.py directly.
- Documentation `for setup.py`.
- Auto filling setup.py entered data, like program name and github repo url, if not provided.
- Reading the .gitignore and using it's exclusions in the tree function, since now it supports patters.
- Pyinstaller to pyproject.toml, it is required by packer.
- For the new launch method a `main` function was added to `main.py`.

### Changed
- Logic for detecting a successful commit is more robust.
- Changed to correct src layout, by having the project name.
- Switched to use sys.exit instead of the placeholder's.
- Cleaned up the code a bit.
- Moved `prompt_user` function to et.
- Removed support for an git folder, now your project must be a git directory.
- Switched to using git to create an archive of your project for GoFile.
- Removed exclusions to packer, now git handles them exclusively.
- setup.py now returns the github repo url.
- All colors for reverting a version to yellow, instead of just white.
- `tree` function now hashes files and the root directory for more accurate project integrity, also removed support for zipfiles.
- The `tree` function in `et` now supports glob pattern matching for filenames, like **/__pycache__.
- The prompt for generating version description to not include ```.
- Removed creation and deletion of the temp project directory in favour of using git to create an archive.
- Pyinstaller is now run from path and has specific dedicated dist and build paths in the cache dir.
- Pyinstaller to be run using the Python executable that the script is ran from.
- Cleaned up some old and now unnceccery imports.
- pyproject.toml to be able to run the program with just `packer` after installation.
- Updated documentation to reflect all the changes and additions.

### Fixed
- Log file name.
- Streamed command output to log, no extra new lines.
- Some minor documentation inaccuracy's and other various changes that don't affect code.
- Stop tracking ignored __pycache__ files.
- input handling for the new `prompt_user` function in the description and version title generation.
- AI prompts to be more consistent cleaner and stricter. Specifically temperature, system and user prompts, limitations.
- Incorrect arhive path, using the version as a description, not the text.
- Updated `main.spec` to the new project structure, also fixed a lot of other random mistakes, essentially rewrote it.

---

## [0.1.0] - 2026.04.29

Initial release of packer, marking the first available version with core features and foundational functionality.
