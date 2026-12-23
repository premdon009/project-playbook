# Contributing

Corrections are welcome, above all to outdated facts and dead links. Open an issue, or a pull request with one topic.

## Items

- Copy the format of the items around it: id, priority, project types, text, then a *Why* line and a *Source* line.
- Take the next free number in the file. Never reuse or renumber an id. If an item goes, its number goes with it.
- Start with a verb. Say what to do, not what is bad.
- A source is a link to a public page that really says it, or the words `field experience`.
- Use *must* only if leaving it out will likely cost data, security or trust.

## Stack entries

- Fill in all five fields. Check version, upkeep and licence on the tool's own site, and set *Checked* to today.
- Say honestly when *not* to use the default.
- If you work for the maker of a tool, say so in the pull request.

## Writing

- Plain words and short sentences, for readers whose first language may not be English.
- Don't copy text from elsewhere. Say it in your own words and link the source.
- Don't name private projects, customers or people.

## Before you open a pull request

```bash
python3 scripts/check.py --links
python3 -m unittest discover -s tests
```

New files must be linked from the README. Changes that readers will notice go into the changelog.

By contributing you agree that your text is published under CC BY 4.0, and your scripts and templates under MIT.
