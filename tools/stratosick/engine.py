#!/usr/bin/env python3
"""Private local weather viewer; fixed public provider endpoints, no stored searches."""

import hmac, json, math, secrets, ssl, time, urllib.request, urllib.error, urllib.parse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PORT = 8770
HOST = f"127.0.0.1:{PORT}"
ORIGIN = "http://" + HOST
CURRENT = "temperature_2m,apparent_temperature,relative_humidity_2m,precipitation,rain,snowfall,weather_code,is_day,cloud_cover,pressure_msl,wind_speed_10m,wind_direction_10m,wind_gusts_10m"
HOURLY = "temperature_2m,precipitation_probability,precipitation,wind_speed_10m,wind_direction_10m,weather_code,is_day"
DAILY = "temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,weather_code,sunrise,sunset,wind_speed_10m_max"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch_json(base, params, allow_list=False):
    url = base + "?" + urllib.parse.urlencode(params)
    opener = urllib.request.build_opener(
        NoRedirect(), urllib.request.HTTPSHandler(context=ssl.create_default_context())
    )
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "STRATOSICK-Desktop/0.0.5",
        },
    )
    with opener.open(req, timeout=15) as response:
        body = response.read(1024 * 1024 + 1)
        if len(body) > 1024 * 1024:
            raise ValueError("Provider response exceeded limit.")
    data = json.loads(body)
    if allow_list and isinstance(data, list):
        return data
    if not isinstance(data, dict) or data.get("error"):
        raise ValueError("Provider returned an error.")
    return data


def coordinates(lat, lon):
    if (
        type(lat) not in (int, float)
        or type(lon) not in (int, float)
        or not math.isfinite(lat)
        or not math.isfinite(lon)
        or not -90 <= lat <= 90
        or not -180 <= lon <= 180
    ):
        raise ValueError("Invalid geography coordinates.")
    return round(lat, 5), round(lon, 5)


def clean_text(v, maximum=120):
    return v[:maximum] if isinstance(v, str) else ""


def location_search(query, fetch=fetch_json):
    if not isinstance(query, str) or not 2 <= len(query.strip()) <= 120:
        raise ValueError("Enter a city, region or postal code.")
    source = fetch(
        "https://geocoding-api.open-meteo.com/v1/search",
        {"name": query.strip(), "count": 8, "language": "en", "format": "json"},
    )
    results = []
    for row in source.get("results", [])[:8]:
        if not isinstance(row, dict):
            continue
        try:
            lat, lon = coordinates(row.get("latitude"), row.get("longitude"))
        except ValueError:
            continue
        name = clean_text(row.get("name"))
        if not name:
            continue
        results.append(
            {
                "name": name,
                "latitude": lat,
                "longitude": lon,
                "region": clean_text(row.get("admin1")),
                "country": clean_text(row.get("country")),
                "timezone": clean_text(row.get("timezone")),
                "elevation": row.get("elevation")
                if type(row.get("elevation")) in (int, float)
                else None,
            }
        )
    return {"results": results, "source": "Open-Meteo Geocoding / GeoNames"}


def weather(lat, lon, fetch=fetch_json):
    lat, lon = coordinates(lat, lon)
    data = fetch(
        "https://api.open-meteo.com/v1/forecast",
        {
            "latitude": lat,
            "longitude": lon,
            "current": CURRENT,
            "hourly": HOURLY,
            "daily": DAILY,
            "forecast_days": 7,
            "timezone": "auto",
            "temperature_unit": "fahrenheit",
            "wind_speed_unit": "mph",
            "precipitation_unit": "inch",
        },
    )
    if not isinstance(data.get("current"), dict):
        raise ValueError("Current weather is not available.")
    return {
        k: data.get(k)
        for k in (
            "latitude",
            "longitude",
            "elevation",
            "timezone",
            "utc_offset_seconds",
            "current",
            "current_units",
            "hourly",
            "hourly_units",
            "daily",
            "daily_units",
        )
    } | {
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "source": "Open-Meteo",
        "data_type": "Weather model estimate / forecast, not radar or station observation",
    }


SPECTRUM_PLACES = (
    ("Vancouver", 49.28, -123.12),
    ("Chicago", 41.85, -87.65),
    ("New York", 40.71, -74.01),
    ("Mexico City", 19.43, -99.13),
    ("São Paulo", -23.55, -46.63),
    ("Santiago", -33.45, -70.67),
    ("Reykjavik", 64.15, -21.94),
    ("London", 51.51, -0.13),
    ("Cairo", 30.04, 31.24),
    ("Nairobi", -1.29, 36.82),
    ("Cape Town", -33.93, 18.42),
    ("Dubai", 25.20, 55.27),
    ("Mumbai", 19.08, 72.88),
    ("Singapore", 1.35, 103.82),
    ("Manila", 14.59, 120.98),
    ("Tokyo", 35.68, 139.69),
    ("Sydney", -33.87, 151.21),
    ("Auckland", -36.85, 174.76),
)
SPECTRUM_KEYS = (
    "temperature_2m",
    "wind_speed_10m",
    "wind_direction_10m",
    "precipitation",
    "pressure_msl",
    "cloud_cover",
    "weather_code",
    "is_day",
)


def spectrum(fetch=None):
    if fetch is None:
        fetch = lambda base, params: fetch_json(base, params, allow_list=True)
    rows = fetch(
        "https://api.open-meteo.com/v1/forecast",
        {
            "latitude": ",".join(str(p[1]) for p in SPECTRUM_PLACES),
            "longitude": ",".join(str(p[2]) for p in SPECTRUM_PLACES),
            "current": ",".join(SPECTRUM_KEYS),
            "timezone": "GMT",
            "temperature_unit": "fahrenheit",
            "wind_speed_unit": "mph",
            "precipitation_unit": "inch",
        },
    )
    if not isinstance(rows, list) or len(rows) != len(SPECTRUM_PLACES):
        raise ValueError("Unexpected multi-location response.")
    output = []
    for (name, lat, lon), row in zip(SPECTRUM_PLACES, rows):
        item = {
            "name": name,
            "latitude": lat,
            "longitude": lon,
            "current": {},
            "units": {},
            "time": None,
            "interval": None,
        }
        if isinstance(row, dict) and not row.get("error"):
            try:
                y, x = coordinates(row.get("latitude"), row.get("longitude"))
                if abs(y - lat) > 1.5 or abs((x - lon + 180) % 360 - 180) > 1.5:
                    raise ValueError("Location mismatch.")
                c = row.get("current")
                if not isinstance(c, dict):
                    raise ValueError("No current values.")
                u = (
                    row.get("current_units")
                    if isinstance(row.get("current_units"), dict)
                    else {}
                )
                for key in SPECTRUM_KEYS:
                    v = c.get(key)
                    item["current"][key] = (
                        v if type(v) in (int, float) and math.isfinite(v) else None
                    )
                    item["units"][key] = clean_text(u.get(key), 20)
                item["time"] = clean_text(c.get("time"), 32) or None
                interval = c.get("interval")
                if type(interval) is int and 0 < interval <= 86400:
                    item["interval"] = interval
            except ValueError:
                pass
        output.append(item)
    if not any(any(v is not None for v in p["current"].values()) for p in output):
        raise ValueError("No model readings available.")
    return {
        "points": output,
        "source": "Open-Meteo",
        "retrieved_utc": datetime.now(timezone.utc).isoformat(),
        "data_type": "Current model estimates at selected cities",
    }


import re, html, unicodedata
from html.parser import HTMLParser
from email.utils import parsedate_to_datetime
from xml.etree import ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, wait
from datetime import timedelta


def clean24(text):
    return " ".join(html.unescape(str(text or "")).split())[:360]


def key24(text):
    return (
        " ".join(
            re.findall(
                r"\w+",
                unicodedata.normalize("NFKD", text.casefold())
                .encode("ascii", "ignore")
                .decode(),
            )
        )
        or text.casefold()
    )


def link24(url, domain=""):
    try:
        u = urllib.parse.urlsplit(url.strip())
        h = (u.hostname or "").lower().rstrip(".")
        if (
            u.scheme not in ("http", "https")
            or u.username
            or u.password
            or u.port not in (None, 80, 443)
        ):
            return ""
        if not re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", h) or h.endswith(
            (".local", ".internal", ".localhost", ".test")
        ):
            return ""
        if domain == "capitalfm.africa" and h in (
            "capitalfm.co.ke",
            "www.capitalfm.co.ke",
        ):
            domain = "capitalfm.co.ke"
        if (
            domain
            and h != domain
            and not h.endswith("." + domain)
            and not (domain == "bbc.com" and h.endswith(".bbc.co.uk"))
        ):
            return ""
        if re.search(
            r"(^|\.)(google|googleusercontent|googlenews|gstatic|googleapis|bing|feedproxy|bit\.ly|goo\.gl|tinyurl|t\.co)(\.|$)",
            h,
        ):
            return ""
        if (
            len(url) > 4096
            or re.search(r"[\x00-\x20\\]", url)
            or "news.google." in urllib.parse.unquote(url).lower()
        ):
            return ""
        if re.match(r"^/(redirect|out|url|click)(/|$)", u.path, re.I):
            return ""
        return u._replace(fragment="").geturl()
    except (ValueError, TypeError, AttributeError):
        return ""


import gzip

CITY25 = {}
for line in """Vancouver|Vancouver,BC|CBC British Columbia|cbc.ca/webfeed/rss/rss-canada-britishcolumbia|Global BC|globalnews.ca/bc/feed/|CityNews Vancouver|vancouver.citynews.ca/feed/
Chicago|Chicago,IL,Chicagoland|Chicago Sun-Times|chicago.suntimes.com/rss/index.xml|WGN|wgntv.com/feed/|NBC Chicago|www.nbcchicago.com/news/local/feed/|Sun-Times Weather|chicago.suntimes.com/weather|Sun-Times News|chicago.suntimes.com/news|Chicago Tribune|www.chicagotribune.com/news/rss2.0.xml
New York|New York City,NYC,Manhattan,Brooklyn,Queens,Bronx|Gothamist|gothamist.com/feed|NY Times Metro|rss.nytimes.com/services/xml/rss/nyt/NYRegion.xml|NBC New York|www.nbcnewyork.com/news/local/feed/
Mexico City|CDMX,Ciudad de Mexico,Mexico City|Mexico News Daily|mexiconewsdaily.com/feed/|La Jornada|www.jornada.com.mx/rss/capital.xml|Chilango|www.chilango.com/feed/
São Paulo|Sao Paulo,SP|Metrópoles São Paulo|www.metropoles.com/sao-paulo/feed|Agência SP|www.agenciasp.sp.gov.br/feed|Agência Brasil|agenciabrasil.ebc.com.br/rss/ultimasnoticias/feed.xml
Santiago|Santiago de Chile,Metropolitana|La Nación Chile|www.lanacion.cl/feed/|El Mostrador Destacado|www.elmostrador.cl/destacado/feed|Cooperativa|www.cooperativa.cl/noticias/site/tax/port/all/rss_3___1.xml
Reykjavik|Reykjavík|Reykjavík Grapevine|grapevine.is/feed/|Iceland Review|www.icelandreview.com/feed/|RÚV|www.ruv.is/rss/frettir
London|London,Greater London|BBC London|feeds.bbci.co.uk/news/england/london/rss.xml|The Guardian London|www.theguardian.com/uk/london/rss|Evening Standard|www.standard.co.uk/news/london/rss
Cairo|Cairo,القاهرة|Egypt Independent|www.egyptindependent.com/feed/|Egyptian Streets|egyptianstreets.com/feed/|Daily News Egypt|www.dailynewsegypt.com/feed/
Nairobi|Nairobi|Capital FM Africa|capitalfm.africa/news/feed/|The Standard Kenya|www.standardmedia.co.ke/rss/kenya.php|Kenya News Agency|www.kenyanews.go.ke/feed/
Cape Town|Cape Town,Kaapstad|Cape Town Etc|www.capetownetc.com/feed/|Cape Town Insider|www.capetown.travel/feed/|The South African|www.thesouthafrican.com/feed/
Dubai|Dubai,دبي|Gulf News|gulfnews.com/stories.rss|Khaleej Times|www.khaleejtimes.com/stories.rss|The National|www.thenationalnews.com/arc/outboundfeeds/rss-latest/?outputType=xml&_website=the-national
Mumbai|Mumbai,Bombay|Indian Express Mumbai|indianexpress.com/section/cities/mumbai/feed/|Times of India Mumbai|timesofindia.indiatimes.com/rssfeeds/-2128838597.cms|Hindustan Times Mumbai|www.hindustantimes.com/feeds/rss/cities/mumbai-news/rssfeed.xml
Singapore|Singapore|CNA Singapore|www.channelnewsasia.com/api/v1/rss-outbound-feed?_format=xml&category=10416|The Straits Times|www.straitstimes.com/news/singapore/rss.xml|Must Share News|mustsharenews.com/feed/
Manila|Metro Manila,Maynila|Rappler|www.rappler.com/feed/|Philippine News Agency|www.pna.gov.ph/rss/latest|GMA News|data.gmanetwork.com/gno/rss/news/feed.xml
Tokyo|Tokyo,東京|Tokyo Weekender|www.tokyoweekender.com/feed/|Japan Times|www.japantimes.co.jp/feed/|Asahi Shimbun|www.asahi.com/rss/asahi/newsheadlines.rdf
Sydney|Sydney,NSW|Sydney Morning Herald|www.smh.com.au/rss/feed.xml|ABC Australia latest|www.abc.net.au/news/feed/51120/rss.xml|The Guardian Sydney|www.theguardian.com/australia-news/sydney/rss
Auckland|Auckland,Tāmaki Makaurau|RNZ|www.rnz.co.nz/rss/national.xml|NZ Herald|www.nzherald.co.nz/arc/outboundfeeds/rss/section/nz/?outputType=xml&_website=nzh|Greater Auckland|www.greaterauckland.org.nz/feed/
""".strip().splitlines():
    city, aliases, *src = line.split("|")
    CITY25[city] = (aliases.split(","), list(zip(src[::2], src[1::2])))


def city25(place, code, original):
    if code and (place, code) not in [("Chicago", "IL"), ("New York", "NY")]:
        return None
    for city, (aliases, _) in CITY25.items():
        if any(key24(place) == key24(x) for x in [city] + aliases if len(x) > 2):
            if (
                city == "London"
                and "," in original
                and any(x in original.casefold() for x in ("canada", "ontario"))
            ):
                return None
            return city
    return None


def domain25(url):
    h = urllib.parse.urlsplit(url).hostname
    if h == "capitalfm.africa":
        return "capitalfm.africa"
    if h == "feeds.bbci.co.uk":
        return "bbc.com"
    if h == "feeds.news24.com":
        return "news24.com"
    return (
        h.removeprefix("www.")
        .removeprefix("rss.")
        .removeprefix("feeds.")
        .removeprefix("data.")
    )


class Redirect25(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        host = urllib.parse.urlsplit(req.full_url).hostname
        dest = urllib.parse.urlsplit(newurl).hostname
        if not dest or not link24(newurl) or not newurl.startswith("https://"):
            return None
        if host.removeprefix("www.") != dest.removeprefix("www."):
            if not (
                host == "capitalfm.africa"
                and dest in ("capitalfm.co.ke", "www.capitalfm.co.ke")
            ):
                return None
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def afd25(point):
    root = "https://api.weather.gov/"
    info = json24(root + "points/" + ",".join(str(round(x, 4)) for x in point))
    office = info["properties"]["gridId"]
    if not re.fullmatch("[A-Z0-9]{3}", office):
        return []
    entries = json24(root + "products/types/AFD/locations/" + office)["@graph"]
    if not entries:
        return []
    item = max(entries, key=lambda x: x["issuanceTime"])
    return [
        (
            "Area forecast discussion · " + office,
            "https://forecast.weather.gov/product.php?site="
            + office
            + "&issuedby="
            + office
            + "&product=AFD&format=CI&version=1&glossary=1",
            item["issuanceTime"],
            "",
        )
    ]


def current25(point):
    url = "https://api.open-meteo.com/v1/forecast?" + urllib.parse.urlencode(
        dict(
            latitude=point[0],
            longitude=point[1],
            current="temperature_2m,wind_speed_10m,weather_code,is_day",
            temperature_unit="fahrenheit",
            wind_speed_unit="mph",
            timezone="GMT",
        )
    )
    c = json24(url)["current"]
    if not all(
        type(c.get(k)) in (float, int) and math.isfinite(c[k])
        for k in ("temperature_2m", "wind_speed_10m")
    ):
        return None
    return dict(
        temp=c["temperature_2m"],
        wind=c["wind_speed_10m"],
        code=c.get("weather_code"),
        day=c.get("is_day"),
        time=c["time"] + "Z",
    )


def get24(url, accept):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "STRATOSICK/029 (local weather and news reader)",
            "Accept": accept,
        },
    )
    with urllib.request.build_opener(Redirect25()).open(req, timeout=6) as r:
        if r.headers.get("Content-Encoding", "").lower() == "gzip":
            with gzip.GzipFile(fileobj=r) as stream:
                raw = stream.read(8000001)
        else:
            raw = r.read(8000001)
    if len(raw) > 8000000:
        raise ValueError("large response")
    return raw


def json24(url):
    return json.loads(get24(url, "application/geo+json, application/json"))


def date24(v):
    v = str(v or "").strip()
    try:
        if re.fullmatch(r"\d{8}T\d{6}Z", v):
            dt = datetime.strptime(v, "%Y%m%dT%H%M%SZ")
        else:
            try:
                dt = datetime.fromisoformat(v.replace("Z", "+00:00"))
            except ValueError:
                dt = parsedate_to_datetime(v)
        return (dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)).astimezone(
            timezone.utc
        )
    except (ValueError, TypeError, OverflowError):
        return None


def rss24(url, host):
    text = get24(
        url, "application/rss+xml, application/atom+xml, application/xml, text/xml"
    ).decode("utf-8-sig", "replace")
    if re.search(r"<!DOCTYPE|<!ENTITY", text, re.I):
        raise ValueError()
    root = ET.fromstring(text)
    for node in root.iter():
        node.tag = node.tag.split("}")[-1]
    if root.tag.lower() not in ("rss", "feed", "rdf"):
        raise ValueError()
    result = []
    for node in (root.findall(".//item") + root.findall(".//entry"))[:100]:
        href = ""
        for a in node.findall("link") + node.findall("guid") + node.findall("id"):
            if a.attrib.get("rel", "alternate") != "alternate":
                continue
            raw = (a.attrib.get("href") or a.text or "").strip()
            if not raw.startswith(("https://", "http://", "/")):
                continue
            href = link24(urllib.parse.urljoin(url, raw), host)
            if href:
                break
        if not href:
            href = link24(
                node.attrib.get(
                    "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}about", ""
                ),
                host,
            )
        if not href:
            continue
        result.append(
            (
                clean24(node.findtext("title")),
                href,
                node.findtext("pubDate")
                or node.findtext("published")
                or node.findtext("date")
                or node.findtext("updated"),
                "",
            )
        )
    return result


class Desk24(HTMLParser):
    def __init__(self, url, host):
        super().__init__()
        self.url = url
        self.host = host
        self.active = ""
        self.links = []
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            a = dict(attrs)
            self.active = link24(
                urllib.parse.urljoin(self.url, a.get("href") or ""), self.host
            )
            self.parts = []

    def handle_data(self, text):
        if self.active:
            self.parts.append(text)

    def handle_endtag(self, tag):
        if tag != "a" or not self.active:
            return
        title = clean24(" ".join(self.parts))
        url = self.active
        self.active = ""
        path = urllib.parse.urlsplit(url).path
        match = re.search(r"/(20\d\d)[/-](\d\d)[/-](\d\d)(?:/|$)", path)
        if len(title) < 12 or len(title) > 260:
            return
        if match and 2000 < int(match.group(1)) < 2100:
            self.links.append((title, url, "-".join(match.groups()), ""))
        elif (
            self.host == "cityofcapegirardeau.org"
            and path.count("/") >= 2
            and not re.search(r"/(category|tag|author|departments|about)/", path)
        ) or (
            self.host == "capecounty.us"
            and re.search(r"meeting|agenda|notice|commission|emergency", title, re.I)
        ):
            self.links.append((title, url, None, ""))


def page24(url, host):
    p = Desk24(url, host)
    p.feed(get24(url, "text/html").decode("utf-8", "replace"))
    p.close()
    return p.links


def indexed29(place, provider, weather=False, broad=False):
    term = place if broad else '"' + place + '"'
    if provider == "CheckNews":
        if weather:
            term = " OR ".join(
                term + " " + word
                for word in ["weather", "snow", "storm", "rain", "forecast"]
            )
        args = dict(q=term, limit=30, max_articles=3, coverage=0, sort="recent")
        payload = json24(
            "https://checknews.org/api/v1/search.php?" + urllib.parse.urlencode(args)
        )
        result = []
        for group in payload["results"]:
            credit = link24(group.get("permalink", ""), "checknews.org")
            if not credit:
                continue
            for article in group.get("articles", []):
                href = link24(article.get("url", ""))
                if href and article.get("title"):
                    result.append(
                        (
                            clean24(article["title"]),
                            href,
                            article.get("published_at"),
                            "",
                            credit,
                        )
                    )
        return result
    if weather:
        term += " (weather OR forecast OR storm OR rain OR snow)"
    url = "https://www.bing.com/news/search?format=rss&q=" + urllib.parse.quote_plus(
        term
    )
    text = get24(url, "application/rss+xml, application/json, text/xml").decode(
        "utf-8-sig", "replace"
    )
    if re.search(r"<!DOCTYPE|<!ENTITY", text, re.I):
        raise ValueError()
    root = ET.fromstring(text)
    if root.tag != "rss":
        raise ValueError()
    result = []
    for row in root.findall("./channel/item")[:60]:
        raw = row.findtext("link") or ""
        try:
            parts = urllib.parse.urlsplit(raw)
            if (
                parts.hostname in ("bing.com", "www.bing.com")
                and parts.path == "/news/apiclick.aspx"
            ):
                raw = urllib.parse.parse_qs(parts.query).get("url", [""])[0]
            href = link24(raw)
            if href and row.findtext("title"):
                result.append(
                    (clean24(row.findtext("title")), href, row.findtext("pubDate"), "")
                )
        except ValueError:
            continue
    return result


def alerts24(point, area):
    query = {"area": area} if area else {"point": ",".join(str(x) for x in point)}
    data = json24(
        "https://api.weather.gov/alerts/active?" + urllib.parse.urlencode(query)
    )
    out = []
    if not isinstance(data.get("features"), list):
        raise ValueError()
    for feature in data["features"]:
        p = feature["properties"]
        if p.get("status") != "Actual" or p.get("messageType") == "Cancel":
            continue
        expire = date24(p.get("expires"))
        if not expire or expire <= datetime.now(timezone.utc):
            continue
        code = p.get("id", "")
        if not code.startswith("urn:"):
            continue
        out.append(
            (
                clean24(p.get("headline") or p.get("event")),
                "https://api.weather.gov/alerts/" + urllib.parse.quote(code, safe=":"),
                p.get("sent"),
                expire.isoformat(),
                str(p.get("description") or "")[:12000]
                + "\n"
                + str(p.get("instruction") or "")[:6000],
            )
        )
    if data["features"] and not out:
        raise ValueError("no usable bulletin records")
    return out


WEATHER24 = re.compile(
    r"\b(weather|avalanche\w*|downpour\w*|snowpack|wintry|sleet|atmospheric river|cold front|sea level|storm surge|high tides?|heat wave|rainfall|haze|windstorm|typhoons?|pluie|orage\w*|neige|météo|regen|gewitter|schnee|pioggia|temporale|chuva|forecast\w*|cold|chill\w*|warm\w*|temperatures?|(?<!geothermal )heat(?:wave|waves)?|tornado\w*|sunny|precipitation|storm\w*|thunder\w*|windy|winds?(?! up\b| down\b| of change)|rain(?:s|y|fall|ing|storms?)?|snow\w*|hail|freez\w*|freeze|frost|ice|icy|breez\w*|fog\w*|drought|hurricane\w*|cyclone\w*|typhoon\w*|flood\w*|lightning|wildfire\w*|blizzard\w*|meteorolog\w*|showers?|monsoon\w*)\b",
    re.I,
)
REGIONS24 = {
    "alabama": "AL",
    "alaska": "AK",
    "arizona": "AZ",
    "arkansas": "AR",
    "california": "CA",
    "colorado": "CO",
    "connecticut": "CT",
    "delaware": "DE",
    "florida": "FL",
    "georgia": "GA",
    "hawaii": "HI",
    "idaho": "ID",
    "illinois": "IL",
    "indiana": "IN",
    "iowa": "IA",
    "kansas": "KS",
    "kentucky": "KY",
    "louisiana": "LA",
    "maine": "ME",
    "maryland": "MD",
    "massachusetts": "MA",
    "michigan": "MI",
    "minnesota": "MN",
    "mississippi": "MS",
    "missouri": "MO",
    "montana": "MT",
    "nebraska": "NE",
    "nevada": "NV",
    "new hampshire": "NH",
    "new jersey": "NJ",
    "new mexico": "NM",
    "new york": "NY",
    "north carolina": "NC",
    "north dakota": "ND",
    "ohio": "OH",
    "oklahoma": "OK",
    "oregon": "OR",
    "pennsylvania": "PA",
    "rhode island": "RI",
    "south carolina": "SC",
    "south dakota": "SD",
    "tennessee": "TN",
    "texas": "TX",
    "utah": "UT",
    "vermont": "VT",
    "virginia": "VA",
    "washington": "WA",
    "west virginia": "WV",
    "wisconsin": "WI",
    "wyoming": "WY",
    "district of columbia": "DC",
}


def region24(value):
    code = REGIONS24.get(value.casefold())
    return code or (value.upper() if value.upper() in REGIONS24.values() else "")


def resolve24(value):
    if not isinstance(value, str):
        raise ValueError()
    v = " ".join(value.split())
    if not 1 <= len(v) <= 80 or not all(c.isalnum() or c in " .,-’'" for c in v):
        raise ValueError()
    match = re.fullmatch(r"([0-9]{5})(?:-[0-9]{4})?", v)
    if match:
        z = match.group(1)
        if z in ("63701", "63702"):
            return "Cape Girardeau", "MO", [37.306, -89.518], z
        row = json24("https://api.zippopotam.us/us/" + z)["places"][0]
        return (
            clean24(row["place name"]),
            row["state abbreviation"],
            list(coordinates(float(row["latitude"]), float(row["longitude"]))),
            z,
        )
    name, _, suffix = v.partition(",")
    if key24(v) in ("cape girardeau", "cape girardeau mo", "cape girardeau missouri"):
        return "Cape Girardeau", "MO", [37.306, -89.518], ""
    code = region24(v)
    if code:
        return (
            next(n.title() for n, c in REGIONS24.items() if c == code),
            code,
            None,
            "",
        )
    return name.strip(), region24(suffix.strip()), None, ""


def geo24(place, code):
    if region24(place):
        return None
    params = dict(name=place, count=10, language="en", format="json")
    if code:
        params["countryCode"] = "US"
    rows = json24(
        "https://geocoding-api.open-meteo.com/v1/search?"
        + urllib.parse.urlencode(params)
    ).get("results", [])
    for r in rows:
        if key24(r.get("name", "")) != key24(place):
            continue
        if code and region24(r.get("admin1", "")) != code:
            continue
        return (
            list(coordinates(r["latitude"], r["longitude"])),
            region24(r.get("admin1", "")) if r.get("country_code") == "US" else "",
            clean24(r.get("admin1") or r.get("country")),
        )
    return None


def reason26(err):
    if isinstance(err, urllib.error.HTTPError):
        return "HTTP " + str(err.code)
    if isinstance(err, ET.ParseError):
        return "invalid XML"
    if isinstance(err, ValueError):
        return "invalid feed"
    if isinstance(getattr(err, "reason", err), TimeoutError):
        return "timeout"
    return "unavailable"


def diagnose26(rows):
    if not rows:
        return 0, "empty feed"
    now = datetime.now(timezone.utc)
    links = [date24(r[2]) for r in rows if r[0] and link24(r[1])]
    if not links:
        return 0, "no direct links"
    dates = [d for d in links if d]
    if not dates:
        return 0, "no valid dates"
    n = sum(d <= now + timedelta(minutes=5) for d in dates)
    return n, str(n) + " dated" if n else "no eligible dates"


def retry31(fetch, *args):
    """One retry for transient news failures only. Respect server backoff."""
    try:
        return fetch(*args)
    except urllib.error.HTTPError as error:
        if error.code not in (408, 500, 502, 503, 504) or (
            error.headers and error.headers.get("Retry-After")
        ):
            raise
    except (urllib.error.URLError, OSError) as error:
        if not isinstance(
            getattr(error, "reason", error), (TimeoutError, ConnectionError)
        ):
            raise
    time.sleep(0.35)
    return fetch(*args)


def reason31(error):
    if isinstance(error, urllib.error.HTTPError):
        return "HTTP " + str(error.code)
    if isinstance(getattr(error, "reason", error), TimeoutError):
        return "timeout after retry"
    if isinstance(error, (ET.ParseError, ValueError, KeyError, TypeError)):
        return "invalid response"
    return "connection unavailable"


def weather31(title, dedicated=False):
    text = re.sub(r"\bICE\b", "", title)
    text = re.sub(
        r"\b(?:ice[ -](?:skating|skate|rink|cream|hockey|show)|chilling (?:details|video|footage|account|confession)|cold case|cold war|economic forecast|sales forecast|earnings forecast|stock forecast|political storm|storm of (?:criticism|protest)|miami heat|oklahoma city thunder|colorado avalanche|seattle storm|heat (?:up|over)|warm welcome|warm wishes|warm hearts|flood of (?:calls|messages|complaints)|wind(?:s)? (?:up|down)|weather the storm|under the weather|hail mary|snow white|blizzard entertainment)\b",
        " ",
        text,
        flags=re.I,
    )
    strong = re.search(
        r"\b(?:weather|meteorolog\w*|rain(?:s|fall|storm|y)?|snow(?:fall|storm|y)?|thunderstorms?|flood(?:s|ing)?|heat ?wave|cold (?:snap|front)|wildfires?|hurricanes?|tornado\w*|blizzards?|wind advisory|storm warning|air quality|red flag warning|tsunami\w*|rip currents?|king tides?|dangerous surf)\b",
        text,
        re.I,
    )
    if strong:
        return True
    if re.search(
        r"\b(?:get a dog|be loved|stock market|box office|nba|nfl|nhl|cryptocurrency|earnings|election forecast)\b",
        title,
        re.I,
    ):
        return False
    if dedicated:
        return True
    return bool(
        WEATHER24.search(text)
        or re.search(
            r"\b(?:clima|lluvia\w*|tormenta\w*|frio|calor|pronostico|chuva\w*|previsao|temperatura\w*|enchente\w*|ulan|bagyo|panahon|vedur|regn|snjor|hali ya hewa|mvua)\b|天気|大雨|台風|降雪|気象|猛暑|寒波|大雪|豪雨|暴風|梅雨|積雪|الطقس|الأمطار",
            key24(text) + " " + text,
            re.I,
        )
    )


def news_lookup(value, feed="weather", snapshot26=None):
    try:
        place, code, point, z = resolve24(value)
    except Exception:
        return dict(
            location="",
            articles=[],
            sources=[],
            noNews="Could not resolve the location. Try the city name.",
            notice="Location lookup failed. Try a city or state name.",
        )
    if not place.strip() or not any(c.isalnum() for c in place):
        return dict(
            location="", articles=[], sources=[], notice="Enter a city, region or ZIP."
        )
    city = city25(place, code, value)
    if key24(value) in ("ny", "new york state"):
        city = None
        place = "New York"
        code = "NY"
    if city:
        place = city
        code = {"Chicago": "IL", "New York": "NY"}.get(city, "")
        if not point:
            point = next([y, x] for n, y, x in SPECTRUM_PLACES if n == city)
    area = None if city else region24(place)
    cape = place.casefold() == "cape girardeau" and code == "MO"
    jobs = {}
    links = []
    cards = []
    status = []
    notices = []

    def add(label, url, domain, kind="rss", scope="region"):
        links.append(dict(title=label, url=url))
        jobs[label] = (scope, lambda: (rss24 if kind == "rss" else page24)(url, domain))

    if feed == "weather":
        jobs["CheckNews weather"] = (
            "index",
            lambda: indexed29(query29, "CheckNews", True),
        )
    jobs["CheckNews"] = ("index", lambda: indexed29(query29, "CheckNews"))
    qualifier = (
        value.split(",", 1)[1].strip()
        if isinstance(value, str) and "," in value
        else ""
    )
    query29 = place if not qualifier or area else place + '" "' + qualifier
    jobs["Bing News RSS"] = (
        "index",
        lambda: indexed29(query29, "Bing", feed == "weather"),
    )
    if feed == "weather":
        # Independent focused queries supplement the broad provider query.
        # Keep local and world search paths unchanged.
        for label, terms in (
            ("Google News weather", "weather OR forecast OR storm"),
            ("Google News precipitation", "rain OR snow OR flooding"),
            ("Google News hazards", "heat OR wind OR wildfire OR hurricane"),
        ):
            jobs[label] = (
                "index",
                lambda terms=terms: reference33(
                    '"' + place + '" (' + terms + ')', "Google News RSS"
                ),
            )
    if city:
        for name, path in CITY25[city][1]:
            url = "https://" + path
            add(
                name,
                url,
                domain25(url),
                "html" if name in ("Sun-Times Weather", "Sun-Times News") else "rss",
                "metro",
            )
    if cape:
        add(
            "KFVS12",
            "https://www.kfvs12.com/arc/outboundfeeds/rss/"
            + ("category/weather/" if feed == "weather" else "")
            + "?outputType=xml",
            "kfvs12.com",
            "rss",
            "wx" if feed == "weather" else "region",
        )
        add(
            "KBSI FOX23",
            "https://www.kbsi23.com/category/"
            + ("weather" if feed == "weather" else "news")
            + "/feed/",
            "kbsi23.com",
            "rss",
            "wx" if feed == "weather" else "region",
        )
        add("KRCU", "https://www.krcu.org/news.rss", "krcu.org")
        add(
            "City of Cape Girardeau",
            "https://www.cityofcapegirardeau.org/news/",
            "cityofcapegirardeau.org",
            "html",
            "public",
        )
        add(
            "Cape County",
            "https://www.capecounty.us/",
            "capecounty.us",
            "html",
            "public",
        )
        add(
            "County emergency office",
            "https://www.capecounty.us/emergency-management",
            "capecounty.us",
            "html",
            "public",
        )
        links.append(dict(title="KBSI newsroom", url="https://www.kbsi23.com/news/"))
        links.append(
            dict(title="Southeast Missourian", url="https://www.semissourian.com/")
        )
    if code == "MO":
        add(
            "Missouri Independent",
            "https://missouriindependent.com/feed/",
            "missouriindependent.com",
            "rss",
            "region" if area else "filter",
        )
    if code == "CA":
        scope = "region" if area else "filter"
        add(
            "CalMatters", "https://calmatters.org/feed/", "calmatters.org", "rss", scope
        )
        add(
            "Los Angeles Times",
            "https://www.latimes.com/california",
            "latimes.com",
            "html",
            scope,
        )
        add(
            "California newsroom",
            "https://www.gov.ca.gov/feed/",
            "gov.ca.gov",
            "rss",
            scope,
        )
        add(
            "Cal OES", "https://news.caloes.ca.gov/feed/", "caloes.ca.gov", "rss", scope
        )
    related = []
    responded = 0
    now = datetime.now(timezone.utc)
    where = place
    if snapshot26 is not None:
        jobs = {
            name: ("metro", lambda key=name: snapshot26[key]) for name in snapshot26
        }
    model = None
    with ThreadPoolExecutor(max_workers=14) as pool:
        if snapshot26 is None and point and feed == "weather":
            model = pool.submit(current25, point)
        if snapshot26 is None and point and code and feed == "weather":
            jobs["NWS Forecast"] = ("forecast", lambda: afd25(point))
        geo = pool.submit(geo24, place, code) if not point and not area else None
        pending = {
            name: (scope, pool.submit(retry31, get))
            for name, (scope, get) in jobs.items()
        }
        if geo:
            try:
                resolved = geo.result()
                if resolved:
                    point, code, sub = resolved
                    if sub:
                        where += ", " + sub
            except Exception:
                pass
        if code == "CA" and "CalMatters" not in pending:
            for pub, url, host, getter in [
                ("CalMatters", "https://calmatters.org/feed/", "calmatters.org", rss24),
                (
                    "Los Angeles Times",
                    "https://www.latimes.com/california",
                    "latimes.com",
                    page24,
                ),
            ]:
                links.append(dict(title=pub, url=url))
                pending[pub] = ("filter", pool.submit(retry31, getter, url, host))
        if code and not area and where == place:
            where += ", " + code
        if snapshot26 is None and (area or (point and code)):
            pending["NWS"] = ("alert", pool.submit(retry31, alerts24, point, area))
            links.append(
                dict(
                    title="NWS active alerts",
                    url="https://api.weather.gov/alerts/active?"
                    + urllib.parse.urlencode(
                        {"area": area}
                        if area
                        else {"point": ",".join(str(x) for x in point)}
                    ),
                )
            )
        if snapshot26 is None and point and not model and feed == "weather":
            model = pool.submit(current25, point)
        if (
            snapshot26 is None
            and feed == "weather"
            and code
            and point
            and "NWS Forecast" not in pending
        ):
            pending["NWS Forecast"] = ("forecast", pool.submit(retry31, afd25, point))
        for name, (scope, task) in pending.items():
            try:
                rows = task.result()
            except Exception as exc:
                reason = reason31(exc)
                status.append(name + " · " + reason)
                continue
            if scope not in ("alert", "forecast", "public") and rows:
                responded += 1
            count = 0
            recent = 0
            for title, url, raw, expiry, *details in rows:
                if not title or not link24(url):
                    continue
                if scope == "public" and feed == "weather" and not weather31(title):
                    continue
                if scope == "public" and raw is None:
                    if re.search(
                        r"application|handbook|\\.pdf$", title + " " + url, re.I
                    ):
                        continue
                    event = re.search(
                        r"\b(\d\d?/\d\d?/20\d\d|[A-Za-z]+ \d{1,2}, 20\d\d)\b", title
                    )
                    if event:
                        try:
                            day = datetime.strptime(
                                event[0], "%m/%d/%Y" if "/" in event[0] else "%B %d, %Y"
                            ).date()
                        except ValueError:
                            continue
                        if day > now.date():
                            continue
                    if any(key24(n["title"]) == key24(title) for n in notices):
                        continue
                    if not re.search(
                        r"briefing|program|agenda|notice|meeting|advisory|closure|emergency|alert|update|announcement|hearing|public safety|closed|opening|commission|election|project",
                        title,
                        re.I,
                    ):
                        continue
                    if len(notices) < 12 and not any(n["url"] == url for n in notices):
                        notices.append(dict(title=title, url=url, publisher=name))
                    continue
                dt = date24(raw)
                if not dt or (
                    scope != "alert"
                    and dt > now + timedelta(minutes=5)
                ):
                    continue
                recent += 1
                match = (" " + key24(place) + " ") in (" " + key24(title) + " ")
                if city and not match:
                    match = any(
                        (" " + key24(alias) + " ") in (" " + key24(title) + " ")
                        for alias in CITY25[city][0]
                        if len(alias) > 2
                    )
                if scope == "filter" and not match:
                    continue
                if scope == "index":
                    token = key24(place)
                    if (
                        not match
                        and (" " + token + " ")
                        not in (
                            " "
                            + key24(
                                urllib.parse.unquote(urllib.parse.urlsplit(url).path)
                            )
                            + " "
                        )
                        and not (not token.isascii() and token in key24(title))
                    ):
                        continue
                if (
                    feed == "weather"
                    and scope not in ("alert", "forecast")
                    and not weather31(title, scope == "wx")
                ):
                    continue
                publisher = (
                    urllib.parse.urlsplit(url).hostname.removeprefix("www.")
                    if scope == "index"
                    else name
                )
                kind = (
                    "NWS bulletin"
                    if scope == "alert"
                    else "NWS forecast"
                    if scope == "forecast"
                    else "Government"
                    if scope == "public"
                    else "Search match · " + name
                    if scope == "index"
                    else "Area match"
                    if match
                    else "Keyword match"
                    if scope == "match"
                    else "Regional"
                )
                cards.append(
                    dict(
                        title=title,
                        url=url,
                        publisher=publisher,
                        kind=kind,
                        via=name,
                        credit=details[0] if scope == "index" and details else "",
                        indexed=dt.isoformat(),
                        precision="day"
                        if len(str(raw)) == 10
                        else "indexed"
                        if name == "GDELT"
                        else "time",
                        expires=expiry,
                        detail=details[0] if scope == "alert" and details else "",
                    )
                )
                count += 1
            if scope == "alert":
                detail = (
                    str(count) + " active bulletins"
                    if count
                    else "no active bulletins returned"
                )
            elif count:
                detail = str(count) + (" match" if count == 1 else " matches")
            elif not rows:
                detail = "no articles parsed"
            elif not recent:
                detail = "no eligible verified dates"
            elif feed == "weather":
                detail = str(recent) + " dated · no weather matches"
            else:
                detail = str(recent) + " dated · none for this search"
            status.append(name + " · " + detail)
        try:
            conditions = model.result() if model else None
        except Exception:
            conditions = None
    seen = set()
    out = []
    cards.sort(
        key=lambda a: (
            a["kind"] == "NWS bulletin",
            a["kind"] == "Area match",
            a["indexed"],
        ),
        reverse=True,
    )
    for a in cards:
        key = key24(a["title"])
        url = (
            a["url"].split("?")[0].rstrip("/")
            if "?" not in a["url"] or "utm_" in a["url"]
            else a["url"]
        )
        if a["kind"] == "NWS bulletin":
            key = url
        if key in seen or url in seen:
            continue
        seen.update((key, url))
        out.append(a)
    tz = next(
        (
            r[1]
            for r in [
                ("Chicago", "America/Chicago"),
                ("Cape Girardeau", "America/Chicago"),
                ("New York", "America/New_York"),
            ]
            if r[0] == place
        ),
        None,
    )
    alerts = [a for a in out if a["expires"]]
    news = [a for a in out if not a["expires"]]
    message = (
        ""
        if news
        else (
            "No matching "
            + ("weather " if feed == "weather" else "")
            + "stories in available sources."
            if responded
            else "No readable news feeds responded. Try again shortly."
        )
    )
    return dict(
        location=where,
        tz=tz,
        conditions=conditions,
        area=area,
        point=point,
        noNews=message,
        related=related if not any(a["via"] != "NWS Forecast" for a in news) else [],
        articles=news[:40] + alerts,
        uniqueStories=len(news),
        storyMatches=sum(not a["expires"] for a in cards),
        sources=status,
        links=links,
        notices=notices,
        notice=(z + " → " if z else "") + where,
        retrieved_utc=now.isoformat(),
    )


def build_page():
    """Bundle the fixed, local viewer assets without a separate build tool."""
    import base64

    root = Path(__file__).resolve().parent

    def asset(match):
        path = root / match.group(1)
        if path.suffix in (".png", ".webp"):
            return base64.b64encode(path.read_bytes()).decode("ascii")
        return path.read_text(encoding="utf-8").strip()

    pattern = r"@@((?:assets|web|data|vendor)/[a-zA-Z0-9.-]+)@@"
    page = (root / "web/index.html").read_text(encoding="utf-8")
    for _ in range(2):
        page = re.sub(pattern, asset, page)
    return page


def reference33(query, provider):
    """Public search indexes, not headline-only feeds."""
    if provider == "Wikipedia":
        data = json24("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(action="query", list="search", srsearch=query, srlimit=20, format="json")))
        return [(clean24(r["title"]), "https://en.wikipedia.org/wiki/" + urllib.parse.quote(r["title"].replace(" ", "_")), None, "", "", clean24(re.sub(r"<[^>]+>", "", r.get("snippet", "")))) for r in data["query"]["search"]]
    if provider == "Google News RSS":
        return rss24("https://news.google.com/rss/search?" + urllib.parse.urlencode(dict(q=query, hl="en-US", gl="US", ceid="US:en")), "")
    if provider == "OpenAlex":
        data = json24("https://api.openalex.org/works?" + urllib.parse.urlencode({"search": query, "per-page": 20}))
        return [(clean24(r.get("display_name") or ""), r.get("doi") or r.get("id") or "", r.get("publication_date"), "", "", "Research publication") for r in data.get("results", [])]
    if provider == "Internet Archive":
        data = json24("https://archive.org/advancedsearch.php?" + urllib.parse.urlencode({"q": query, "fl[]": ["identifier", "title", "date", "description"], "rows": 20, "output": "json"}, doseq=True))
        return [(clean24(str(r.get("title") or "")), "https://archive.org/details/" + urllib.parse.quote(r["identifier"], safe=""), r.get("date"), "", "", clean24(str(r.get("description") or ""))[:400]) for r in data.get("response", {}).get("docs", []) if r.get("identifier")]
    data = json24("https://www.loc.gov/search/?" + urllib.parse.urlencode(dict(q=query, fo="json", c=20)))
    return [(clean24(r.get("title", "")), r.get("id", ""), None, "", "", clean24(" ".join(r.get("description") or []))) for r in data.get("results", []) if isinstance(r.get("description", []), list)]


def topic30(value):
    if not isinstance(value, str) or not 1 <= len(value.strip()) <= 180:
        raise ValueError("Enter a topic.")
    phrase = " ".join(value.split()).replace("“", '"').replace("”", '"')
    exact = phrase.startswith('"') and phrase.endswith('"') and len(phrase) > 2
    ignore = set(
        "a an and any are around about what's week today at by can could did do does find for from give happening has have how i in is it latest me near news of on please recent report reports search show some stories tell the there this to was were what when where which who why with would".split()
    )
    words = re.findall(r"[\w]+(?:[-’'][\w]+)*", phrase, flags=re.UNICODE)
    terms = list(
        dict.fromkeys(w.casefold() for w in words if w.casefold() not in ignore)
    )
    if not terms:
        terms = [w.casefold() for w in words]
    if not terms:
        raise ValueError("Enter a topic.")
    search = phrase if exact else " ".join(terms)
    now = datetime.now(timezone.utc)
    cards = []
    status = []
    success = 0
    pool = ThreadPoolExecutor(max_workers=7)
    try:
        pending = {
            name: pool.submit(indexed29, search, name, broad=True)
            for name in ("CheckNews", "Bing News RSS")
        }
        pending.update({name: pool.submit(reference33, search, name) for name in ("Wikipedia", "Library of Congress", "Google News RSS", "OpenAlex", "Internet Archive")})
        done, _ = wait(pending.values(), timeout=8)
        for name, job in pending.items():
            if job not in done:
                job.cancel()
                status.append(name + " · timed out")
                continue
            try:
                items = job.result()
            except Exception as error:
                status.append(
                    name
                    + " · "
                    + (
                        "HTTP " + str(error.code)
                        if isinstance(error, urllib.error.HTTPError)
                        else "timed out"
                        if isinstance(getattr(error, "reason", error), TimeoutError)
                        else "unavailable"
                    )
                )
                continue
            success += 1
            found = 0
            for title, url, raw, expiry, *extra in items:
                dt = date24(raw)
                href = link24(url)
                if (
                    not href
                    or not title
                    or (dt and dt > now + timedelta(minutes=5))
                ):
                    continue
                label = " ".join(re.findall(r"\w+", (title + " " + (extra[1] if len(extra) > 1 else "")).casefold()))
                if (
                    exact
                    and " ".join(re.findall(r"\w+", phrase.casefold())) not in label
                ):
                    continue
                score = sum(
                    t in label or (len(t) > 4 and t.endswith("s") and t[:-1] in label)
                    for t in terms
                )
                cards.append(
                    dict(
                        title=title,
                        url=href,
                        via=name,
                        publisher=urllib.parse.urlsplit(href).hostname.removeprefix(
                            "www."
                        ),
                        indexed=dt.isoformat() if dt else "",
                        credit=extra[0] if extra else "",
                        snippet=extra[1] if len(extra) > 1 else "",
                        score=score,
                    )
                )
                found += 1
            status.append(name + " · " + str(len(items)) + " retrieved / " + str(found) + " accepted")
    finally:
        pool.shutdown(wait=False, cancel_futures=True)
    cards.sort(key=lambda x: (x["score"], x["indexed"]), reverse=True)
    # Interleave equally relevant results across providers.
    counts = {}
    for item in cards:
        key = (item["score"], item["via"])
        item["provider_rank"] = counts.get(key, 0)
        counts[key] = item["provider_rank"] + 1
    cards.sort(key=lambda x: (-x["score"], x["provider_rank"]))
    seen = set()
    results = []
    for item in cards:
        title = " ".join(re.findall(r"\w+", item["title"].casefold()))
        parsed = urllib.parse.urlsplit(item["url"])
        params = [
            (k, v)
            for k, v in urllib.parse.parse_qsl(parsed.query)
            if not k.startswith("utm_")
        ]
        href = (
            parsed._replace(query=urllib.parse.urlencode(params), fragment="")
            .geturl()
            .rstrip("/")
        )
        if title in seen or href in seen:
            continue
        seen.update((href, title))
        results.append(item)
    return dict(articles=results, sources=status, available=success, terms=search)


def main():
    page = build_page()
    token = secrets.token_urlsafe(32)
    page = page.replace(
        'name="stratosick-session" content=""',
        'name="stratosick-session" content="' + token + '"',
        1,
    ).encode()
    last = 0.0
    spectrum_cache = None
    spectrum_at = 0.0
    news_at = {}

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def setup(self):
            super().setup()
            self.connection.settimeout(20)

        def reply(self, status, data, mime="application/json; charset=utf-8"):
            if not isinstance(data, bytes):
                data = json.dumps(data, allow_nan=False).encode()
            self.send_response(status)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("X-Frame-Options", "DENY")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.headers.get("Host") != HOST or self.path.split("?", 1)[0] != "/":
                return self.reply(404, {"error": "Not found."})
            self.reply(200, page, "text/html; charset=utf-8")

        def do_POST(self):
            nonlocal last, spectrum_cache, spectrum_at, news_at
            if (
                self.headers.get("Host") != HOST
                or self.headers.get("Origin") != ORIGIN
                or not hmac.compare_digest(
                    self.headers.get("X-Stratosick-Session", ""), token
                )
                or self.path
                not in (
                    "/api/geocode",
                    "/api/weather",
                    "/api/spectrum",
                    "/api/weather-news",
                )
            ):
                return self.reply(403, {"error": "Invalid local session."})
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if (
                    not 0 < size <= 1024
                    or self.headers.get("Content-Type", "").split(";")[0]
                    != "application/json"
                ):
                    raise ValueError("Invalid request.")
                obj = json.loads(self.rfile.read(size))
                if not isinstance(obj, dict):
                    raise ValueError("Invalid request.")
                if self.path != "/api/weather-news" and time.monotonic() - last < 1.0:
                    return self.reply(
                        429, {"error": "Please wait a moment before another lookup."}
                    )
                if self.path != "/api/weather-news":
                    last = time.monotonic()
                if self.path == "/api/spectrum":
                    if obj:
                        raise ValueError("Unexpected spectrum input.")
                    if spectrum_cache is None or time.monotonic() - spectrum_at >= 120:
                        spectrum_cache = spectrum()
                        spectrum_at = time.monotonic()
                    result = spectrum_cache
                elif self.path == "/api/weather-news":
                    feed = obj.get("feed", "weather")
                    if feed not in ("weather", "local", "topic"):
                        raise ValueError()
                    now = time.monotonic()
                    if now - news_at.get(feed, -100) < 1:
                        return self.reply(
                            429, {"error": "Wait a second before refreshing this feed."}
                        )
                    news_at[feed] = now
                    result = (
                        topic30(obj.get("query"))
                        if feed == "topic"
                        else news_lookup(obj.get("location"), feed)
                    )
                else:
                    result = (
                        location_search(obj.get("query"))
                        if self.path == "/api/geocode"
                        else weather(obj.get("latitude"), obj.get("longitude"))
                    )
                self.reply(200, result)
            except (ValueError, TypeError):
                self.reply(
                    400, {"error": "Invalid input or unavailable provider response."}
                )
            except (OSError, urllib.error.URLError):
                self.reply(
                    502,
                    {
                        "error": "Weather provider unavailable. No substitute values displayed."
                    },
                )

    class LocalServer(HTTPServer):
        allow_reuse_address = True

    try:
        server = LocalServer(("127.0.0.1", PORT), Handler)
    except OSError:
        print("STRATOSICK port 8770 is busy. Close an existing session first.")
        return
    with server:
        print("GLITCHBYTE // STRATOSICK — world map viewer", flush=True)
        print("Open manually: " + ORIGIN + "/", flush=True)
        print("Ctrl+C ends the session. No searches are saved.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nSTORM SESSION CLOSED.")


if __name__ == "__main__":
    main()
