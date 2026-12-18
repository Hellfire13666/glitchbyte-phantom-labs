<div align="center">

# STRATOSICK

**GLITCHBYTE LABS　 /　 ATMOSPHERIC OBSERVATION LABORATORY**

[Launch](#launch)　✦　[World Search](#world-search)　✦　[Black Atlas](#black-atlas)　✦　[Underground Signal](#underground-signal)　✦　[Inside the build](#inside-the-build)

<img src="assets/stormwatch.png" alt="STRATOSICK concept artwork with neon lightning and an illustrated weather console" width="100%">

*The sky is a living organism.*
<sub>Original concept artwork　·　Build 047　·　Python 3.10+　·　Local browser viewer</sub>

</div>

Explore the night side of Earth, follow a storm on radar, then read what people in its path are reporting. STRATOSICK brings weather, world clocks and local headlines into one browser tab.

## Launch

From the extracted project folder on Linux or macOS, run

```sh
./stratosick
```

If your ZIP extractor dropped the executable bit, run `sh stratosick`. On Windows use `py -3 engine.py`. The Python standard library is enough.

Open [the local viewer](http://127.0.0.1:8770/) manually. Keep the terminal open and press **Ctrl+C** to stop. This copy runs from its own folder. Stop any other STRATOSICK viewer first because both use port 8770.

**First flight**　Select **Black atlas**, search for **Dublin**, then choose **Local News**. Open **Read full screen** and use **A+** to enlarge a headline. Press **Esc** to return. Switch to **Weather** and search for another place. Each map keeps its own search.

## World Search

Use the bar above the maps for any news topic. No location is required. Try **Show me earthquake damage in Japan** or **Find news about space exploration**. Both examples are clickable and editable.

Search uses keywords from your sentence across available provider dates (no local age cutoff; providers may limit coverage). Put a phrase in double quotes to look for those words together in the headline. Switch between **Best match** and **Newest first**, then select **Back to map** to close the reader without moving the map. World Search queries CheckNews, Bing News RSS, Google News RSS, Wikipedia, Library of Congress, OpenAlex and Internet Archive. Avoid entering private information.

## Black Atlas

<img src="assets/atlas.webp" alt="Black Atlas artwork showing luminous coastlines and arcs connecting cities across the night sky" width="100%">

**World clock**　Toggle city labels, city lights, day and night, or aurora effects. The luminous connections are artwork.

**Atmospheric Pulse**　Refresh readings to compare model estimates at 18 sample cities. Switch between temperature, wind, rain, pressure, cloud cover and sky conditions. The 18-city filter only narrows that list. Use **Find on map** to search beyond it.

**Weather**　Choose a model point or open observed radar. Check the time on the frame. A blank area can mean missing coverage. The animated wind and colorful demo layers are simulations. Use [official weather warnings](https://www.weather.gov/) for US safety decisions.

## Underground Signal

| Choose | What comes back |
| --- | --- |
| **Local News** | Recent reporting across topics for a place name or resolved US ZIP |
| **Weather** | Weather headlines and available forecasts, with other topics labeled separately |
| **NWS** | US bulletins grouped separately from the story count |
| **Sources ↗** | Provider responses, matches before deduplication, unique story count and how many are shown |

The top location box and the sidebar share successful results for the same place and category for 60 seconds in this tab. **Refresh news** requests a new check, including US bulletins. For urgent weather decisions, check [NWS](https://www.weather.gov/) directly.

**Sources** opens a separate report grouping providers with results, providers with no matching stories and requests that failed. A timeout or temporary server error triggers one retry. A provider refusing access does not.

Search covers the past seven days. The reader keeps up to 40 distinct stories plus applicable alerts. Multiple outlets can carry the same story. A place name can match a team or another town, so check the byline and location before sharing.

**A feed can fail independently.** If one source times out, read the results from the others. If Weather is quiet, try Local News. Search results depend on publication dates, indexing and coverage.

## Inside the build

| Component | Source |
| --- | --- |
| Local server and news engine | [engine.py](engine.py) |
| Reader, maps and animation | [web/map.js](web/map.js) |
| Layout and neon palette | [web/index.html](web/index.html) · [web/style.css](web/style.css) |
| Geography and artwork | [data](data) · [assets](assets) |
| Offline checks | [tests](tests) |

Run `python3 -B -m unittest discover -s tests -v` to check the viewer without contacting providers. The server assembles the page at startup. Restart after editing the files.

[Data sources, privacy and credits](docs/SOURCES.md)　✦　[Release notes](CHANGELOG.md)

<div align="center"><sub>GLITCHBYTE LABS　 ✦　 STRATOSICK　 /　 047</sub></div>

## Build 046: Weather Signal Expansion

Weather news adds three independent Google News RSS topic searches, retaining the existing weather relevance and location checks. No local age cutoff. Provider availability varies. Local News and World Search are unchanged. Existing artwork retained; no new artwork.

## Build 047: Black Atlas First

The Black Atlas hero precedes World Search and regional maps. Weather view retains World Search above its controls.
