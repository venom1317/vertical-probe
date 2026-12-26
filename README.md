# vertical-probe

Check an ffprobe JSON export against a 1080 × 1920 delivery target. Run ffprobe -v error -show_streams -of json clip.mp4 > clip.json first. Rotation metadata is honored. Assumes square pixels and uses the first non-cover video stream. Warnings reflect editing preferences.

## Try it offline

Use Python 3.10+ with no dependencies. Save your input as UTF-8 and replace example.txt with its path.

~~~sh
python main.py example.txt
~~~

### Sample input

~~~
{"streams":[{"codec_type":"video","width":1920,"height":1080,"avg_frame_rate":"30000/1001","side_data_list":[{"rotation":90}]}]}
~~~

### Expected JSON

~~~json
{
  "width": 1080,
  "height": 1920,
  "fps": 29.97002997002997,
  "warnings": [
    "No audio stream"
  ]
}
~~~

Import `analyze(text)` from main.py to use the same logic in a pipeline. Invalid input exits with status 2.

## Contributing

Run `python -m unittest -v`. Include a small anonymized failing example and a regression test with fixes. Keep private exports out of commits.

Released under CC0 1.0. See LICENSE.
