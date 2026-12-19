My website code. Edit in `/src` and the build script writes to `/site`.

To locally build and preview:
```python
python3 build.py ## in root folder
cd site && python3 -m http.server 8000
```
