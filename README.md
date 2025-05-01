# template-consumer

A template repository for a standard Python 3.10 consumer.

## Creating a new consumer

1. Press the `Use this template` button at the top of the Github repository page.
2. Follow the steps to create the new repository from the template.
3. Clone the newly created repository and create a new dev branch.
4. From the new repository's root directory, run:

        python3 init_new_consumer.py
        
5. Enter the name of the new application (in kebab-case), and the topic it should listen on.
6. Delete the `init_new_consumer.py` file.
7. Create a pull-request for your initial commit.

The python 3 script requires no external dependencies, and swaps out the template keywords
in the consumer skeleton template with the values based on the consumer name and port you
specify.

## Under the hood

The `init` script asks for an application name in kebab-case and the initial kafka topic to poll. It then derives the 
following keywords:

* `{{new_application_name}}` - the application name indicated at the prompt. Used in descriptive labels for the application.
* `{{new_application}}` - the new application name in snake_case. Used in directory and package names.
* `{{new_application_shout}}` - the new application name in SHOUT_CASE. Used in `settings.py` for environment variables.
* `{{new_application_topic}}` - the initially polled topic name as it exists in kafka. Used in `constants/topics.py`
* `{{new_application_topic_shout}}` - a constant used to refer to the topic above

The script scans every file looking for tokens to replace: if it detects changes after attempting a substitution, it
rewrites the adjusted file (otherwise it leaves it alone). In this way you can add whatever files the template application
needs, and so long as you include these template tokens, they'll be substituted by the script.

The script also renames any file or directory names that contain `{{new_application}}`, substituting the token value, and
renaming the file if detects a change.


## pre-commit

[Optional] see [here](https://www.notion.so/orchardhomes/Python-Setup-09b92c83160249c29e87a98dec79af5f#16a8a7b97fff41f4a2c5c95b2de2592e) for setting up the [pre-commit](https://pre-commit.com/) hooks for this repo
just some hooks to run before `git commit` that clean the code up so you don’t have to do it manually
