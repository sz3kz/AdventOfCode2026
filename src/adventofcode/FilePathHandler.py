import pathlib
import git

class FilePathHandler():
    def __init__(self):
        git_repo = git.Repo(pathlib.Path(__file__).resolve(), search_parent_directories=True)
        self.repository_root: pathlib.Path = pathlib.Path(git_repo.git.rev_parse("--show-toplevel"))
    
    def append_repository_root(self, filename):
        return self.repository_root / f"{filename}"
