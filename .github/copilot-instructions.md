# Workflow

The environment variable `DEPS_IMAGE` contains the Docker image with all dependencies pre-installed.
**All project code and tests MUST run inside this container:**

```bash
docker run --rm -v "$(pwd):/repo" -w /repo "$DEPS_IMAGE" python3 -m pytest tests/test_prettytable.py::TestBasic::test_horizontal_align_char_setter tests/test_style.py::TestStyle::test_style[MARKDOWN] tests/test_style.py::TestStyle::test_style_align[MARKDOWN] tests/test_style.py::TestStyle::test_style_reset[MARKDOWN] -xvs
```

Do NOT `pip install` on the host — the container already has everything.
Make sure all tests passed after making changes.
