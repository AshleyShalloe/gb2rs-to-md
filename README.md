# gb2rs-to-md

## What is this?

[GB2RS](https://rsgb.org/main/gb2rs/) is the weekly radio broadcast news service of the [Radio Society of Great Britain](https://rsgb.org/).

News scripts are provided on the RSGB website in docx format, and are read on the air by various newsreaders across the country.

Personally, I find docx a bit annoying to read due to the fixed font size. `gb2rs-to-md` is a cheeky little commandline script that pulls the latest docx and converts it to markdown instead.

## Is this repo official in any way?

Absolutely not. Nor does it host any RSGB copyrighted content.

## How do I use this thing?

First you install it:

```bash
## pip install straight from the github repo
pip install git+https://github.com/AshleyShalloe/gb2rs-to-md.git
```

Then you run it:

```bash
gb2rs-to-md
```

If you're being really fancy, you might consider piping it into [Glow](https://github.com/charmbracelet/glow), which
is a nice terminal-based markdown viewer.

```bash
gb2rs-to-md | glow -p
```
