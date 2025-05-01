from pathlib import Path
from typing import List

TOKEN_NEW_APPLICATION = '{{new_application}}'
TOKEN_NEW_APPLICATION_NAME = '{{new_application_name}}'
TOKEN_NEW_APPLICATION_SHOUT = '{{new_application_shout}}'
TOKEN_NEW_APPLICATION_TOPIC = '{{new_application_topic}}'
TOKEN_NEW_APPLICATION_TOPIC_SHOUT = '{{new_application_topic_shout}}'

new_application = None
new_application_name = None
new_application_shout = None
new_application_topic = None
new_application_topic_shout = None

README = 'README.md'
README_TEMPLATE = 'README.template.md'

IGNORE_SUBDIRS = ['.git', 'venv', '.venv', '__pycache__']


def main() -> None:
    _get_inputs()
    _process_files()
    _replace_readme()
    print('All done!')


def _get_inputs() -> None:
    print('What is the name of the new consumer (with dashes pls)? (i.e. my-new-consumer)', end=' ')
    application_name = str(input()).strip()
    print('What is one topic the consumer will be listening to? (i.e. some-kafka-feed)', end=' ')
    topic_name = str(input()).strip()
    _set_globals(application_name, topic_name)


def _set_globals(service_name: str, topic_name: str) -> None:
    global new_application, new_application_name, new_application_shout, \
        new_application_topic, new_application_topic_shout
    new_application = service_name.replace('-', '_')
    new_application_name = service_name
    new_application_shout = service_name.replace('-', '_').upper()
    new_application_topic = topic_name
    new_application_topic_shout = topic_name.replace('-', '_').upper()


def _process_files() -> None:
    cwd = Path.cwd()
    _handle_dir(cwd)


def _handle_dir(dir: Path) -> None:
    subdirs = _adjust_subdirs(dir)
    _adjust_files(dir)
    for subdir in subdirs:
        _handle_dir(subdir)


def _adjust_files(dir: Path) -> None:
    files = [x for x in dir.iterdir() if x.is_file()]
    for file in files:
        _rewrite_file(file)


def _rewrite_file(file: Path) -> None:
    print(f'updating {file}')
    with file.open('r') as read_file:
        data = read_file.read()

    adjusted_data = data.replace(TOKEN_NEW_APPLICATION, new_application) \
        .replace(TOKEN_NEW_APPLICATION_NAME, new_application_name) \
        .replace(TOKEN_NEW_APPLICATION_SHOUT, new_application_shout) \
        .replace(TOKEN_NEW_APPLICATION_TOPIC, new_application_topic) \
        .replace(TOKEN_NEW_APPLICATION_TOPIC_SHOUT, new_application_topic_shout)

    if data != adjusted_data:
        with file.open('w') as write_file:
            write_file.write(adjusted_data)


def _adjust_subdirs(dir: Path) -> List[Path]:
    subdirs = [x for x in dir.iterdir() if x.is_dir() and x.name not in IGNORE_SUBDIRS]
    return [_adjust_subdir(d) for d in subdirs]


def _adjust_subdir(subdir: Path) -> Path:
    if TOKEN_NEW_APPLICATION not in subdir.name:
        return subdir

    new_name = subdir.name.replace(TOKEN_NEW_APPLICATION, new_application)
    print(f'renaming directory {subdir} -> {new_name}')
    new_dir = subdir.parent / new_name
    subdir.rename(new_dir)
    return new_dir


def _replace_readme() -> None:
    print(f'replacing {README} with {README_TEMPLATE}')
    cwd = Path.cwd()
    readme = cwd / README
    readme_template = cwd / README_TEMPLATE

    readme.unlink()
    readme_template.rename(readme)


if __name__ == '__main__':
    main()
