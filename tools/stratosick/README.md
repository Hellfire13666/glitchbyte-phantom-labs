<div align="center">

# 🦠 S T R A T O S I C K

### ⚡ GLITCHBYTE LABS // ATMOSPHERIC OBSERVATION LABORATORY ⚡

**BLACK ATLAS · WORLD SEARCH · UNDERGROUND SIGNAL**

<img src="assets/stormwatch.png" alt="STRATOSICK original neon lightning and weather console artwork" width="100%">

### *THE SKY IS A LIVING ORGANISM.*

**🌩️ FOLLOW THE STORM　✦　🌍 EXPLORE THE WORLD　✦　📡 TRACE THE SIGNAL**

[🚀 Launch](#-launch--ignite-the-lab)　·　[🔎 World Search](#-world-search--follow-the-headlines)　·　[🌌 Black Atlas](#-black-atlas--the-living-earth)　·　[📡 Underground Signal](#-underground-signal--local-intelligence)　·　[🧬 Inside the Lab](#-inside-the-lab--under-the-hood)

</div>

---

The planet doesn't sit still. Neither does its news.

**STRATOSICK** is a local, browser-based atmospheric observation lab. Explore the night side of Earth, track weather and radar, check world clocks, and discover what people are reporting in the path of a storm. Maps, weather intelligence, and headlines share one electric control room.

**Python 3.10+ · Local browser viewer · Standard-library server · Original GLITCHBYTE artwork**

## 🚀 Launch // Ignite the Lab

### ⚡ One Paste // No ZIP Required

For Linux or macOS with Git and Python 3.10+ installed, paste this entire line into your terminal:

```sh
git clone --depth 1 https://github.com/Hellfire13666/glitchbyte-phantom-labs.git stratosick-lab && cd stratosick-lab/tools/stratosick && ./stratosick
```

This retrieves the repository into a new `stratosick-lab` folder and starts the local viewer. No manual ZIP download or extraction is needed. Open [the viewer](http://127.0.0.1:8770/) manually. To launch again from the original parent directory, run `cd stratosick-lab/tools/stratosick && ./stratosick`.

### Manual launch

From the extracted project folder on **Linux or macOS**, run:

```sh
./stratosick
```

If extraction removed executable permissions, use `sh stratosick`. On **Windows**, run `py -3 engine.py`. No third-party Python packages are required.

Open **[127.0.0.1:8770](http://127.0.0.1:8770/)** in your browser. Keep the terminal open while exploring and press **Ctrl+C** to stop. Stop any other STRATOSICK viewer before launching another copy, since both use port 8770.

**⚡ First flight:** Open **Black Atlas** → search for **Dublin** → choose **Local News**. Select **Read full screen**, enlarge a headline with **A+**, then press **Esc** to return. Switch to **Weather** and explore a different location. Each map keeps its own search.

## 🔎 World Search // Follow the Headlines

**One search box. A whole planet of stories.**

Search for any topic without specifying a location. The built-in editable examples include **Show me earthquake damage in Japan** and **Find news about space exploration**.

Use quoted phrases for exact headline wording. Switch between **Best match** and **Newest first**, and select **Back to map** to return without moving the map.

**Signal sources:** CheckNews · Bing News RSS · Google News RSS · Wikipedia · Library of Congress · OpenAlex · Internet Archive.

World Search searches across available provider dates without a local age cutoff. Providers may still limit coverage. Search using public topics, not private information.

## 🌌 Black Atlas // The Living Earth

<img src="assets/atlas.webp" alt="Original Black Atlas artwork with luminous coastlines and city connections" width="100%">

**🌐 World Clock**  
Explore cities and time zones. Toggle city labels, city lights, day/night views, and aurora effects. The luminous connections are illustrative artwork.

**🧪 Atmospheric Pulse**  
Refresh model estimates for 18 sample cities. Explore temperature, wind, rain, pressure, cloud cover, and sky conditions. Filter the sample-city list, or use **Find on map** to explore beyond it.

**🌦️ Weather and Radar**  
Choose a model point or open observed radar. Check each frame's timestamp. Blank areas can indicate missing coverage. Animated wind and colorful demo layers are simulations, not live observations.

For safety-critical US weather decisions, check [official National Weather Service warnings](https://www.weather.gov/).

## 📡 Underground Signal // Local Intelligence

**Find the story behind the location.**

| Signal | What you get |
| --- | --- |
| **📰 Local News** | Reporting across topics for a place name or resolved US ZIP |
| **🌧️ Weather** | Weather headlines and available forecasts; unrelated stories labeled separately |
| **⚠️ NWS** | US weather bulletins displayed separately from news-story counts |
| **🔬 Sources ↗** | Provider responses, matches before deduplication, unique results, and displayed story counts |

The top location field and sidebar share successful results for the same place and category for **60 seconds** within the tab. **Refresh news** requests another check, including US bulletins.

**Sources ↗** separates providers returning stories, providers without matching stories, and failed requests. Temporary server errors and timeouts get one retry; access refusals do not.

Local News covers the **past seven days** and displays up to **40 distinct stories**, plus relevant alerts. Shared stories can appear across multiple outlets, and place names can be ambiguous. Always check the reporting outlet and actual location before sharing.

**⚡ Signal rule:** One feed failing does not shut down the others. If Weather returns little, try Local News. For urgent situations, use [NWS](https://www.weather.gov/) directly.

## 🧬 Inside the Lab // Under the Hood

| Laboratory component | Explore the source |
| --- | --- |
| **🧠 Signal Engine** | [Python server and news engine](engine.py) |
| **🗺️ Atlas Circuitry** | [Reader, maps, and animation](web/map.js) |
| **🎨 Chromatic Interface** | [Interface](web/index.html) · [Neon palette](web/style.css) |
| **🌍 Geographic Specimens** | [Map data](data) · [Original artwork](assets) |
| **🧪 Verification Chamber** | [Offline tests](tests) |

Run the built-in tests from the project directory:

```sh
python3 -B -m unittest discover -s tests -v
```

These checks do not contact news providers. The server assembles the viewer at startup, so restart after editing project files.

[📚 Data sources, privacy & credits](docs/SOURCES.md)　·　[🗂️ Development history](CHANGELOG.md)

---

<div align="center">

### ⚡ GLITCHBYTE LABS ⚡

**STRATOSICK // ATMOSPHERIC OBSERVATION LABORATORY**

*The sky is a living organism.*

**Independent minds. Electric worlds. No ordinary forecast.**

**CREATED BY ROSIEGLITCHBYTE 💜**

</div>
