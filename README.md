# weather-fit 🌦️👔

Weather outfit assistant CLI - 查询城市天气并推荐穿搭

## 功能特点

- 🌡️ 查询城市天气预报（温度、湿度、风速、降水概率）
- 👔 基于天气数据智能推荐穿搭
- 🌍 支持拼音和中文城市名
- 📅 支持 1-7 天预报
- 🎨 美观的终端输出格式

## 安装

```bash
pip install weather-fit
```

或从源码安装：

```bash
git clone https://github.com/yourusername/weather-fit.git
cd weather-fit
pip install -e .
```

## 使用方法

### 基本用法

```bash
# 拼音城市名
weather-fit beijing

# 中文城市名
weather-fit 北京

# 3天预报
weather-fit shanghai --days 3
```

### 输出示例

```
正在查询 beijing 的天气...
🏙️ Beijing 天气预报  2026-04-16
┏━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┓
┃ 项目            ┃ 详情        ┃
┡━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━┩
│ 🌡️ 温度         │ 13°C ~ 17°C │
│ 💧 湿度         │ 87%         │
│ 🌬️ 风速         │ 1 km/h      │
│ 🌧️ 降水概率     │ 95%         │
└─────────────────┴─────────────┘

👔 今日穿搭建议
┏━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┓
┃ 时段/类型       ┃ 建议               ┃
┡━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━┩
│ 📅 日间         │ 长袖 + 薄外套/毛衣 │
│ 🌅 早晚         │ 厚外套必备         │
└─────────────────┴────────────────────┘

🎒 配件建议
┏━━━━━━━━━━━━━┓
┃ 配件        ┃
┡━━━━━━━━━━━━━┩
│ • 雨伞/雨衣 │
└─────────────┘

💡 特殊提示
┏━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ 提示                     ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ • 降水概率高，请携带雨具 │
└──────────────────────────┘
```

## 技术栈

- Python 3.10+
- [Typer](https://typer.tiangolo.com/) - CLI框架
- [httpx](https://www.python-httpx.org/) - HTTP客户端
- [Rich](https://rich.readthedocs.io/) - 终端美化
- [Open-Meteo](https://open-meteo.com/) - 免费天气API

## License

MIT
