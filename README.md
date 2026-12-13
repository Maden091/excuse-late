# excuse-late

A tiny program built for one purpose: delivering the funniest
possible excuse for arriving late, in a single deadpan line.

## Running it

```sh
python3 main.py
```

That prints one line to stdout and exits with status 0. There
are no dependencies and no imports; the standard library is
not even needed. Before printing, a guard function verifies
the text is non-empty, unpadded, and free of line breaks, so
the output cannot accidentally grow a second line.

## Why this excuse

The joke treats a sleeping cat as a landlord whose authority
must be respected, turning a small delay into a matter of
property law. The setup sounds almost plausible; the final
clause is where it collapses.

## Licence

Released under the MIT licence; the full text lives in the
accompanying `LICENSE` file.
