<!-- daily -->
## 每日壁纸（固定链接，每天自动换图，141 张一轮不重复）

```text
https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/daily/today.jpg
```

- 国内备用节点：`gcore.jsdelivr.net` / `testingcf.jsdelivr.net` / `cdn.jsdmirror.com` 替换域名即可
- 元数据（当天标题、原图直链、来源）：`https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/daily/today.json`
- 机制：GitHub Actions 每天北京时间 06:00 从洗牌队列取下一张覆盖 `today.jpg` 并清理 jsDelivr 缓存；141 张用完一轮再重新洗牌，相邻两轮首尾也不重复。

---

# Wallpapers · NASA & SpaceX 高清壁纸集

共 **141** 张高清横版壁纸，托管在 GitHub 公开仓库，通过 jsDelivr CDN 加速分发，无后端、免 API Key，链接直接丢浏览器或 `<img>` 标签即可使用。

## 目录

| 目录 | 数量 | 内容 |
|---|---|---|
| `spacex/` | 70 | SpaceX 官方精选（发射 / 星舰 / 回收 / 太空概念）（2048px 宽） |
| `wp/` | 21 | NASA 官方 1920×1080 桌面壁纸（纯图无水印，16:9 直用） |
| `nasa/` | 50 | NASA 官方横版摄影（极光 / 星轨 / 星云 / 地球） |

全部图片的机器可读清单见 [`index.json`](./index.json)。

## 直链格式

```
https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/<目录>/<文件名>.jpg
```

国内访问 `cdn.jsdelivr.net` 不稳定时，直接把域名换成下面任意一个即可（路径完全不变）：
- `https://gcore.jsdelivr.net`
- `https://testingcf.jsdelivr.net`
- `https://cdn.jsdmirror.com`

示例：

```
https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/01.jpg
https://gcore.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/01.jpg
```

## 前端随机抽一张壁纸（示例）

```html
<script>
async function randomWallpaper(group = "all") {
  const idx = await fetch("https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/index.json").then(r => r.json());
  let pool = idx.images;
  if (group !== "all") pool = pool.filter(x => x.group === group);
  const pick = pool[Math.floor(Math.random() * pool.length)];
  return pick.url; // 换 gcore 节点可在此 replace
}
// 用法：randomWallpaper("wp").then(u => document.body.style.background = `url(${u}) center/cover no-repeat`)
</script>
```

## 全部壁纸预览与链接


### spacex/ — SpaceX 官方精选（发射 / 星舰 / 回收 / 太空概念）

| [龙飞船掠过地球与新月](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/01.jpg) | [轨道上的龙飞船](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/02.jpg) | [暮色中的发射塔架](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/03.jpg) | [暮光弧线光轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/04.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/01.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/02.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/03.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/04.jpg" width="220"> |

| [夜射金色烟云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/05.jpg) | [晨光中的海上回收箭](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/06.jpg) | [海岸发射全景](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/07.jpg) | [蓝调时刻的完美弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/08.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/05.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/06.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/07.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/08.jpg" width="220"> |

| [暮色星舰发射塔](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/09.jpg) | [海滩上的星舰剪影](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/10.jpg) | [金色星环轨迹](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/11.jpg) | [熔金暮色回收着陆](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/12.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/09.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/10.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/11.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/12.jpg" width="220"> |

| [霞光细弧](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/13.jpg) | [蓝天下的回收剪影](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/14.jpg) | [蓝调回收着陆](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/15.jpg) | [尾焰涡流特写](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/16.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/13.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/14.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/15.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/16.jpg" width="220"> |

| [水面倒影夜射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/17.jpg) | [暗云中的夜射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/18.jpg) | [深蓝尾迹俯冲](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/19.jpg) | [碧海白烟发射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/20.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/17.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/18.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/19.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/20.jpg" width="220"> |

| [高空金焰](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/21.jpg) | [紫罗兰夜射光柱](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/22.jpg) | [晚霞中的紫色光轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/23.jpg) | [龙飞船与晚霞](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/24.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/21.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/22.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/23.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/24.jpg" width="220"> |

| [金色光轨夜射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/25.jpg) | [夜空斜向流星](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/26.jpg) | [夜空大弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/27.jpg) | [星舰穿越云层](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/28.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/25.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/26.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/27.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/28.jpg" width="220"> |

| [星舰引擎点火穿云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/29.jpg) | [十字光辉夜射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/30.jpg) | [与太阳同框](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/31.jpg) | [晨光金焰发射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/32.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/29.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/30.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/31.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/32.jpg" width="220"> |

| [孤勇火箭穿暗云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/33.jpg) | [星舰橙色烟云测试](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/34.jpg) | [飞船掠过气态行星 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/35.jpg) | [未来火星基地 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/36.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/33.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/34.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/35.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/36.jpg" width="220"> |

| [粉霞中的星舰](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/37.jpg) | [星空下的星舰](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/38.jpg) | [海面金色倒影](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/39.jpg) | [蓝天回收着陆](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/40.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/37.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/38.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/39.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/40.jpg" width="220"> |

| [碧海发射倒影](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/41.jpg) | [熔金尾焰纹理](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/42.jpg) | [蓝调光柱](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/43.jpg) | [双弧线光轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/44.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/41.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/42.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/43.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/44.jpg" width="220"> |

| [Roadster 跑车与地球](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/45.jpg) | [跑车掠过地球弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/46.jpg) | [驾驶舱窗外的地球](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/47.jpg) | [猎鹰重型双助推回收](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/48.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/45.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/46.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/47.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/48.jpg" width="220"> |

| [海滩双弧线轨迹](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/49.jpg) | [尾焰斜冲苍穹](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/50.jpg) | [橙色火云夜射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/51.jpg) | [极简金色弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/52.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/49.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/50.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/51.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/52.jpg" width="220"> |

| [海上平台回收箭](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/53.jpg) | [雾中着陆金光](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/54.jpg) | [仰拍橙色尾焰](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/55.jpg) | [暮色发射场全景](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/56.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/53.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/54.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/55.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/56.jpg" width="220"> |

| [暮光高塔火箭](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/57.jpg) | [星舰掠过土星环 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/58.jpg) | [舷窗里的火星日落 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/59.jpg) | [金色引擎尾焰 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/60.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/57.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/58.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/59.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/60.jpg" width="220"> |

| [星际飞船与火星 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/61.jpg) | [粉霞起飞 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/62.jpg) | [穿越云海 · 概念](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/63.jpg) | [金云夜射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/64.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/61.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/62.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/63.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/64.jpg" width="220"> |

| [蓝色暮光弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/65.jpg) | [暗夜金火发射](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/66.jpg) | [雷霆光轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/67.jpg) | [光环着陆平台](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/68.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/65.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/66.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/67.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/68.jpg" width="220"> |

| [金色双弧夜轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/69.jpg) | [暮色发射塔](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/70.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/69.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/spacex/70.jpg" width="220"> |


### wp/ — NASA 官方 1920×1080 桌面壁纸（纯图无水印，16:9 直用）

| [发光河流 · 南美潘帕斯河网](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/01.jpg) | [降落伞与云海](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/02.jpg) | [极光与剪影](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/03.jpg) | [极光之辉](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/04.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/01.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/02.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/03.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/04.jpg" width="220"> |

| [棉花糖晚霞下的发射场](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/05.jpg) | [升空 · 月牙与火箭](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/06.jpg) | [星轨与地平线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/07.jpg) | [阳光下的雪原云海](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/08.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/05.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/06.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/07.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/08.jpg" width="220"> |

| [火箭点火升空](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/09.jpg) | [地球弧面的霞光](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/10.jpg) | [划破夜空的轨迹](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/11.jpg) | [云海上的货运飞船](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/12.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/09.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/10.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/11.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/12.jpg" width="220"> |

| [地平线升起的月亮](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/13.jpg) | [红色极光流](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/14.jpg) | [大气层的橙蓝渐变](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/15.jpg) | [紫色银河下的地球](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/16.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/13.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/14.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/15.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/16.jpg" width="220"> |

| [蓝色冰云纹理](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/17.jpg) | [火箭尾焰](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/18.jpg) | [穹顶舱舷窗](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/19.jpg) | [太空行走](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/20.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/17.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/18.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/19.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/20.jpg" width="220"> |

| [太空舱圆窗](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/21.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/wp/21.jpg" width="220"> |


### nasa/ — NASA 官方横版摄影（极光 / 星轨 / 星云 / 地球）

| [极光与金色城市灯光](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/01.jpg) | [绿色极光弧](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/02.jpg) | [极光下的灯火](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/03.jpg) | [红紫极光与地平线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/04.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/01.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/02.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/03.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/04.jpg" width="220"> |

| [红绿极光带](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/05.jpg) | [俯视绿色极光 · 大地脉络](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/06.jpg) | [极光地平线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/07.jpg) | [绿色极光云团](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/08.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/05.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/06.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/07.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/08.jpg" width="220"> |

| [绿色极光涌流](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/09.jpg) | [紫红色银河气辉](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/10.jpg) | [晨昏线柔光](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/11.jpg) | [繁星与空间站太阳能板](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/12.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/09.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/10.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/11.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/12.jpg" width="220"> |

| [黄绿气辉](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/13.jpg) | [星空与地球弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/14.jpg) | [红色极光与冰原](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/15.jpg) | [彩虹气辉丝带](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/16.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/13.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/14.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/15.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/16.jpg" width="220"> |

| [侧视螺旋星系](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/17.jpg) | [银河与地平线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/18.jpg) | [地球边缘的日晕](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/19.jpg) | [银河拱桥](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/20.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/17.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/18.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/19.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/20.jpg" width="220"> |

| [银河星尘](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/21.jpg) | [彩色星轨弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/22.jpg) | [舷窗外的星轨画框](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/23.jpg) | [星轨弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/24.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/21.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/22.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/23.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/24.jpg" width="220"> |

| [金色地平线星轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/25.jpg) | [星轨线条](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/26.jpg) | [极光与星光](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/27.jpg) | [星轨与空间站](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/28.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/25.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/26.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/27.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/28.jpg" width="220"> |

| [放射状星轨](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/29.jpg) | [礁湖星云（暖色）· 哈勃](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/30.jpg) | [船底座星云「景观」· 哈勃](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/31.jpg) | [蓝金云雾星云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/32.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/29.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/30.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/31.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/32.jpg" width="220"> |

| [蝴蝶星云 · 哈勃](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/33.jpg) | [行星状星云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/34.jpg) | [蓝粉星云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/35.jpg) | [蓝色大气层弧线](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/36.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/33.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/34.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/35.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/36.jpg" width="220"> |

| [斜掠的绿色极光](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/37.jpg) | [地球与红日](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/38.jpg) | [地球云海与日出](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/39.jpg) | [橙蓝大气层渐变](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/40.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/37.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/38.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/39.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/40.jpg" width="220"> |

| [船底座星云「宇宙悬崖」· 韦伯](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/41.jpg) | [蟹状星云 · 超新星遗迹](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/42.jpg) | [沙漏星云](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/43.jpg) | [双喷流星云「蝴蝶之翼」· 哈勃](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/44.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/41.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/42.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/43.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/44.jpg" width="220"> |

| [玫瑰星云（红外）· WISE](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/45.jpg) | [草帽星系 · 哈勃](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/46.jpg) | [涡状星系「经典之美」](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/47.jpg) | [向日葵星系](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/48.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/45.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/46.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/47.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/48.jpg" width="220"> |

| [土星「最伟大的肖像」· 卡西尼](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/49.jpg) | [木星云层 · 朱诺号](https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/50.jpg) |
| <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/49.jpg" width="220"> | <img src="https://cdn.jsdelivr.net/gh/W7LL-E/WallpaperX@main/nasa/50.jpg" width="220"> |


> 图片来源：SpaceX 官方 Flickr、NASA 官方图像库与 ISS 官方壁纸页。仅供个人桌面壁纸使用。
