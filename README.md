# file-tree-cli

Print a directory tree with file sizes, from the command line. Python standard library only, nothing to install. It only reads the directory. It never changes anything.

## Usage

```bash
python3 file_tree.py [path] [--depth N] [--hidden]
```

- `path` defaults to the current directory.
- `--depth` limits how deep it goes. Default is 3.
- `--hidden` includes dotfiles, which are skipped by default.

## Example

```bash
$ python3 file_tree.py demo
demo/
|-- a.txt (6 B)
`-- sub/
    `-- big.bin (2.0 KB)

1 directories, 2 files
```

Sizes are shown in B, KB, MB, or GB. A path that is not a directory exits with code 2 and an error message.
