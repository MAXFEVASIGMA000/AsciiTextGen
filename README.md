# ASCII Font Generator

A simple one-file Python tool that turns normal text into awesome ASCII art banners.

Create cool terminal titles, README headers, logos, and profile banners in seconds.

## Features

✅ Convert text into ASCII art
✅ Multiple colors
✅ Save banners to a `.txt` file
✅ Simple terminal interface
✅ Lightweight and beginner friendly
✅ One Python file

## Demo

Input:

```text
HELLO
```

Output:

```text
 _   _ _____ _     _     ___
| | | | ____| |   | |   / _ \
| |_| |  _| | |   | |  | | | |
|  _  | |___| |___| |__| |_| |
|_| |_|_____|_____|_____\___/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/MAXFEVASIGMA/AsciiTextGen.git
```

Install requirements:

```bash
pip install pyfiglet colorama
```

## Usage

Run:

```bash
python ascii_banner.py
```

Enter your text:

```text
Enter text: My Project
```

Choose a color:

```text
1) Green
2) Cyan
3) Red
4) Yellow
5) White
```

Your banner will be generated instantly.

## Saving Output

The program can save your banner:

```text
Save to file? (y/n): y
```

Creates:

```text
banner.txt
```

which you can use in:

* README files
* Terminal projects
* Discord profiles
* Project headers

## How It Works

ASCII Font Generator uses:

* `pyfiglet` for ASCII text generation
* `colorama` for terminal colors

The program converts normal characters into large text-based designs.

## Requirements

* Python 3.8+
* pyfiglet
* colorama

## Roadmap

Future ideas:

* [ ] More font choices
* [ ] Animated banners
* [ ] Export directly to README.md
* [ ] Random color mode
* [ ] Custom ASCII fonts
* [ ] Terminal preview mode

## License

MIT License
