# Where the data goes

The server binds to the local loopback interface. It creates a temporary session token at startup, keeps short-lived state in memory and does not write search history. Browser history, external sites and provider logging are separate. Keep the server local.

Searching a location can send its name, ZIP or coordinates to providers. Use a city name if you prefer to avoid submitting a precise location. Opening an article takes you to an external site.

| Provider | Role |
| --- | --- |
| [Open-Meteo](https://open-meteo.com/) | Geocoding and weather model estimates |
| [Zippopotam.us](https://www.zippopotam.us/) | US ZIP lookup |
| [RainViewer](https://www.rainviewer.com/) | Observed radar frames and tiles requested by the browser |
| [National Weather Service](https://www.weather.gov/) | US alerts and forecast discussions |
| [CheckNews](https://checknews.org/desarrolladores.php?ui=en) | Search and story coverage links |
| [Bing News RSS](https://www.bing.com/news/) | Personal news reader search results |
| Local publishers | Additional RSS, Atom and newsroom pages where configured |

General search works outside the supplemental publisher list. Search terms and weather filters can miss stories or find unrelated matches. An inaccessible alert feed does not establish that an area is safe. The app checks the alert expiry time, but it does not monitor changes continuously.

## Credits

- [Leaflet](https://leafletjs.com/) powers the maps. The bundled distribution includes its [copyright and license notices](../vendor/leaflet-notices.txt).
- [Natural Earth](https://www.naturalearthdata.com/) supplies the geographic outlines. Place and clock data use [IANA time zones](https://www.iana.org/time-zones).
- STRATOSICK identity and original artwork belong to the GlitchByte Labs project. No general reuse license has been selected for the project code or artwork.
- Provider terms apply separately. This package is designed for a personal local viewer. Check usage and attribution requirements before redistribution, commercial use or public hosting.
