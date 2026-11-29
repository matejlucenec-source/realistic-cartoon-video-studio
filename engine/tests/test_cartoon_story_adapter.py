import unittest
from cartoon_story_adapter import to_upstream_storyboard, validate_story

class StoryAdapterTests(unittest.TestCase):
    def test_maps_all_umbrella_mixup_scenes(self):
        import json
        from pathlib import Path
        story_path = Path(__file__).parents[2] / "stories/001_the_umbrella_mixup/SCENES.json"
        story = json.loads(story_path.read_text(encoding="utf-8"))
        result = to_upstream_storyboard(story)
        self.assertEqual(len(result["scenes"]), 11)
        self.assertEqual(result["duration"], 230.0)
        self.assertIn("white star sticker", result["scenes"][1]["visual_description"])
        self.assertIn("silver moon sticker", result["scenes"][1]["visual_description"])

    def test_rejects_duplicate_scene_ids(self):
        with self.assertRaises(ValueError):
            validate_story({"title": "x", "scenes": [
                {"scene_id": "S1", "duration_seconds": 1},
                {"scene_id": "S1", "duration_seconds": 1}
            ]})

if __name__ == "__main__":
    unittest.main()
