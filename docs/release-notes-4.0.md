# rmakers 4.0

1 January 2027

This release brings the rhythm makers up to date with Abjad 4.0.
Use Python 3.14 or later and install LilyPond 2.26.0 or later separately
to engrave the results.

```sh
python -m pip install "abjad==4.0" "rmakers==4.0"
```

- If you compare LilyPond source in rhythm tests, check passages with
  non-dyadic time signatures such as 5/12. Abjad no longer inserts an
  expected-warning command for these meters.
- The public export list no longer advertises the unavailable names
  `hide_trivial` and `__version_info__`. Read `rmakers.__version__` for
  the version string.
- Both the wheel and source distribution include the package’s typing
  marker. The Git tag for this release is `4.0`.

See the [rhythm examples](https://abjad.github.io/rmakers/) and the
[Abjad 4.0 migration notes](https://github.com/Abjad/abjad/releases/tag/4.0)
before updating existing scores.
