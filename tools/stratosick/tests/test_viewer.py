"""Local fixtures only. No providers or API keys are needed."""

from datetime import datetime, timezone, timedelta
from unittest import TestCase
from unittest.mock import patch

import engine


class ViewerTests(TestCase):
    def test_assets(self):
        page = engine.build_page()
        self.assertNotIn("@@", page)
        self.assertEqual(page.count('name="stratosick-session" content=""'), 1)
        self.assertIn("data:image/png;base64,iVBOR", page)
        self.assertIn("data:image/webp;base64,UklG", page)
        self.assertIn("function render24(", page)

    def test_news_and_alerts_have_independent_counts(self):
        now = datetime.now(timezone.utc)
        stamp = now.isoformat()
        expiry = (now + timedelta(hours=1)).isoformat()
        articles = [
            (f"Forecast {i}", f"https://example.org/{i}", stamp, "") for i in range(53)
        ]
        articles += articles[:10]
        alerts = [
            ("Watch", f"https://api.weather.gov/alerts/{i}", stamp, expiry, "Test")
            for i in range(45)
        ]
        with patch.multiple(
            engine,
            indexed29=lambda *_: [],
            rss24=lambda *_: [],
            page24=lambda *_: articles,
            alerts24=lambda *_: alerts,
        ):
            data = engine.news_lookup("CA", "local")
        self.assertEqual(data["storyMatches"], 63)
        self.assertEqual(data["uniqueStories"], 53)
        self.assertEqual(len(data["articles"]), 85)
        self.assertEqual(sum(bool(a["expires"]) for a in data["articles"]), 45)

    def test_unlisted_city_when_one_provider_fails(self):
        now = datetime.now(timezone.utc)

        def provider(place, name, *_):
            if name == "CheckNews":
                raise TimeoutError
            return [
                (f"{place} rain", "https://example.org/rain", now.isoformat(), ""),
                (
                    f"{place} snow",
                    "https://example.org/old",
                    (now - timedelta(days=10)).isoformat(),
                    "",
                ),
            ]

        with (
            patch.object(engine, "indexed29", provider),
            patch.object(engine, "geo24", return_value=None),
        ):
            result = engine.news_lookup("Lyon", "weather")
        self.assertEqual([a["title"] for a in result["articles"]], ["Lyon rain", "Lyon snow"])
        self.assertTrue(any("timeout" in s for s in result["sources"]))

    def test_external_links(self):
        for url in [
            "javascript:alert(1)",
            "file:///etc/passwd",
            "https://user@example.org/story",
        ]:
            self.assertFalse(engine.link24(url))

    def test_topic_search_is_independent_of_location(self):
        now = datetime.now(timezone.utc)

        def provider(query, name, broad=False):
            self.assertTrue(broad)
            self.assertEqual(query, "space exploration")
            return [
                (
                    "Space exploration report",
                    "https://example.org/mission",
                    now.isoformat(),
                    "",
                ),
                (
                    "Space exploration archive",
                    "https://example.org/archive",
                    (now - timedelta(days=15)).isoformat(),
                    "",
                ),
            ]

        with (
            patch.object(engine, "indexed29", provider),
            patch.object(engine, "geo24") as geo,
            patch.object(engine, "reference33", side_effect=TimeoutError),
        ):
            result = engine.topic30("Find news about space exploration")
        geo.assert_not_called()
        self.assertEqual(result["available"], 2)
        self.assertEqual(
            [r["title"] for r in result["articles"]], ["Space exploration report", "Space exploration archive"]
        )

    def test_exact_phrase_and_source_failure(self):
        def provider(query, name, broad=False):
            if name == "Bing News RSS":
                raise TimeoutError
            return [
                (
                    t,
                    f"https://example.org/{i}",
                    datetime.now(timezone.utc).isoformat(),
                    "",
                )
                for i, t in enumerate(
                    ["School closures today", "School announces closures"]
                )
            ]

        with patch.object(engine, "indexed29", provider), patch.object(engine, "reference33", side_effect=TimeoutError):
            result = engine.topic30('"school closures"')
        self.assertEqual(result["available"], 1)
        self.assertEqual(
            [r["title"] for r in result["articles"]], ["School closures today"]
        )

    def test_retry_only_transient_errors(self):
        from unittest.mock import Mock
        from urllib.error import HTTPError, URLError

        unstable = Mock(side_effect=[URLError(TimeoutError()), ["recovered"]])
        with patch.object(engine.time, "sleep"):
            self.assertEqual(engine.retry31(unstable), ["recovered"])
            self.assertEqual(unstable.call_count, 2)
            for code in (403, 429):
                denied = Mock(
                    side_effect=HTTPError(
                        "https://example.org/", code, "blocked", {}, None
                    )
                )
                with self.assertRaises(HTTPError):
                    engine.retry31(denied)
                denied.assert_called_once()

    def test_weather_headlines(self):
        for title in [
            "A cold case reopened",
            "Miami Heat wins at home",
            "The economy is chilling. If you want to be loved, get a dog",
            "ICE agents at airport",
            "Stock forecast for California",
        ]:
            self.assertFalse(engine.weather31(title), title)
        for title in [
            "Heavy rain delays game",
            "California heat wave",
            "Cold front brings snow",
            "Dangerous surf along coast",
            "Flood risk after wildfire",
        ]:
            self.assertTrue(engine.weather31(title), title)

    def test_no_general_fallback_in_weather(self):
        story = (
            "California cold case",
            "https://example.org/news",
            datetime.now(timezone.utc).isoformat(),
            "",
        )
        with patch.multiple(
            engine,
            indexed29=lambda *args: [story],
            reference33=lambda *args: [],
            rss24=lambda *_: [],
            page24=lambda *_: [],
            alerts24=lambda *_: [],
        ):
            result = engine.news_lookup("California", "weather")
            self.assertFalse(result["articles"] or result["related"])
            self.assertEqual(
                engine.news_lookup("California", "local")["uniqueStories"], 1
            )

    def test_world_reference_and_provider_relevance(self):
        with patch.object(engine, "indexed29", return_value=[("Historic disaster", "https://example.org/story", None, "")]), patch.object(engine, "reference33", return_value=[("Great Flood of 1993", "https://en.wikipedia.org/wiki/Great_Flood_of_1993", None, "", "", "Missouri floods")]):
            result = engine.topic30("Missouri floods 1993")
        self.assertEqual(result["available"], 7)
        self.assertEqual(len(result["articles"]), 2)
        self.assertEqual(result["articles"][0]["title"], "Great Flood of 1993")

    def test_world_provider_failure_isolated(self):
        def refs(query, provider):
            if provider == "Wikipedia":
                raise TimeoutError()
            return [(provider, "https://example.org/" + provider.replace(" ", "-"), None, "")]
        with patch.object(engine, "indexed29", side_effect=TimeoutError), patch.object(engine, "reference33", side_effect=refs):
            result = engine.topic30("space exploration")
        self.assertEqual(result["available"], 4)
        self.assertEqual(len(result["articles"]), 4)
        self.assertIn("Wikipedia · timed out", result["sources"])

    def test_weather_expansion_isolated_and_historical(self):
        stamp = (datetime.now(timezone.utc) - timedelta(days=90)).isoformat()
        with patch.multiple(engine, indexed29=lambda *args: [], rss24=lambda *args: [], page24=lambda *args: [], alerts24=lambda *args: []), patch.object(engine, "reference33", return_value=[("California flood warning", "https://example.org/flood", stamp, ""), ("California stock forecast", "https://example.org/stock", stamp, "")]) as refs:
            weather = engine.news_lookup("California", "weather")
            self.assertEqual(refs.call_count, 3)
            self.assertEqual(weather["uniqueStories"], 1)
            self.assertEqual(weather["articles"][0]["title"], "California flood warning")
            engine.news_lookup("California", "local")
            self.assertEqual(refs.call_count, 3)
