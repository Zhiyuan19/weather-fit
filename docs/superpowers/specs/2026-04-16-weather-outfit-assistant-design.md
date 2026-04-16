# Weather Outfit Assistant CLI - Design Spec

**Date:** 2026-04-16
**Status:** Approved
**Author:** Hermes Agent

## 1. Project Overview

**Project Name:** weather-fit
**Type:** CLI Tool (Command-Line Interface)
**Core Functionality:** Query city weather from Open-Meteo API and recommend outfit suggestions
**Target Users:** Regular daily users who want practical weather-based clothing advice

## 2. Technology Stack

| Component | Technology | Justification |
|-----------|------------|---------------|
| Language | Python 3.10+ | Best Chinese support, rapid development |
| CLI Framework | Typer | Beautiful CLI, auto-generates help |
| HTTP Client | httpx | Async-capable, modern, fast |
| Weather API | Open-Meteo | Free, no API key required |
| Data Parsing | Built-in json | No extra dependencies |

## 3. Core Features

### 3.1 Weather Query
- Input: City name (pinyin or Chinese, e.g., `beijing` or `北京`)
- Geocoding: Use Open-Meteo Geocoding API to convert city name to coordinates
- Weather Data: Fetch current weather + 7-day forecast from Open-Meteo

### 3.2 Outfit Recommendation Engine
Rules-based recommendation based on:
- Temperature (high/low range)
- Humidity percentage
- Wind speed
- Precipitation probability

### 3.3 Output Format
Detailed display with:
- City name and date
- Current temperature (high/low)
- Humidity
- Wind speed
- Precipitation probability
- Detailed outfit suggestions by time of day
- Accessories recommendations
- Special notes (rain gear, sun protection, etc.)

## 4. User Interface

### 4.1 Command Structure
```bash
weather-fit [CITY] [OPTIONS]
```

### 4.2 Options
| Option | Description | Default |
|--------|-------------|---------|
| `--days` | Number of forecast days (1-7) | 1 |
| `--lang` | Language (zh/en) | zh |

### 4.3 Example Usage
```bash
# Query weather for Beijing
weather-fit beijing

# Query 3-day forecast
weather-fit 北京 --days 3

# English output
weather-fit shanghai --lang en
```

### 4.4 Output Example
```
┌─────────────────────────────────────┐
│  🏙️ 北京 天气预报  2026-04-17        │
├─────────────────────────────────────┤
│  🌡️ 温度：8°C ~ 22°C                │
│  💧 湿度：45%                       │
│  🌬️ 风速：12 km/h                  │
│  🌧️ 降水概率：20%                   │
├─────────────────────────────────────┤
│  👔 今日穿搭建议：                    │
│                                     │
│  📅 日间（15-22°C）：                │
│     轻薄长袖衬衫 + 牛仔裤             │
│                                     │
│  🌅 早晚（8-12°C）：                 │
│     薄外套必备（夹克/开衫）           │
│                                     │
│  🎒 配件建议：                       │
│     • 遮阳帽（紫外线指数中等）        │
│     • 墨镜（optional）               │
│                                     │
│  💡 特殊提示：                       │
│     降水概率低，无需携带雨具          │
└─────────────────────────────────────┘
```

## 5. Data Flow

```
User Input (city name)
       │
       ▼
┌──────────────────┐
│  Geocoding API   │  Open-Meteo Geocoding
│  (city → coords) │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Weather API     │  Open-Meteo Forecast
│  (coords → data) │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Recommendation   │  Rule-based outfit
│  Engine          │  suggestion logic
└────────┬─────────┘
         │
         ▼
   Formatted Output
```

## 6. API Endpoints Used

### 6.1 Geocoding
```
GET https://geocoding-api.open-meteo.com/v1/search
Parameters:
  - name: city name
  - count: 1
  - language: zh / en
```

### 6.2 Weather Forecast
```
GET https://api.open-meteo.com/v1/forecast
Parameters:
  - latitude: float
  - longitude: float
  - current: temperature_2m, relative_humidity_2m, wind_speed_10m, precipitation_probability
  - daily: temperature_2m_max, temperature_2m_min, precipitation_probability_max, wind_speed_10m_max
  - timezone: auto
```

## 7. Outfit Recommendation Rules

### 7.1 Temperature Zones
| Zone | Range | Recommendation |
|------|-------|----------------|
| Hot | > 28°C | Short sleeves, light pants |
| Warm | 20-28°C | Light long sleeves, normal pants |
| Mild | 10-20°C | Jacket, layered clothing |
| Cool | 0-10°C | Heavy jacket, sweater |
| Cold | < 0°C | Down jacket, warm layers |

### 7.2 Wind Speed Rules
| Level | Speed | Suggestion |
|-------|-------|------------|
| Calm | < 10 km/h | No special |
| Breezy | 10-30 km/h | Windbreaker recommended |
| Windy | 30-50 km/h | Windproof jacket |
| Strong | > 50 km/h | Stay home if possible |

### 7.3 Rain Rules
| Probability | Suggestion |
|-------------|------------|
| < 20% | No rain gear needed |
| 20-50% | Consider umbrella |
| > 50% | Rain gear required |

## 8. Error Handling

| Error | User Message |
|-------|--------------|
| City not found | "未找到城市 '{city}'，请检查拼写" |
| Network error | "网络连接失败，请检查网络" |
| API error | "天气服务暂时不可用，请稍后重试" |

## 9. Project Structure

```
weather-fit/
├── weather_fit/
│   ├── __init__.py
│   ├── main.py          # CLI entry point (Typer)
│   ├── api.py           # Open-Meteo API client
│   ├── geocoder.py      # City name to coordinates
│   ├── recommender.py   # Outfit recommendation engine
│   └── formatter.py     # Output formatting
├── tests/
│   ├── test_api.py
│   ├── test_recommender.py
│   └── test_formatter.py
├── docs/
│   └── superpowers/
│       └── specs/
│           └── 2026-04-16-weather-outfit-assistant-design.md
├── pyproject.toml
├── README.md
└── LICENSE
```

## 10. Acceptance Criteria

- [ ] `weather-fit beijing` returns weather and outfit suggestions
- [ ] `weather-fit 北京` works with Chinese input
- [ ] `weather-fit shanghai --days 3` shows 3-day forecast
- [ ] Output is detailed and well-formatted
- [ ] Graceful error handling for invalid city names
- [ ] Graceful error handling for network failures
- [ ] Unit tests cover core recommendation logic
