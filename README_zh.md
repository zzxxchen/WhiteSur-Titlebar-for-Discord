# WhiteSur Titlebar for Discord

[English](README.md) | [中文](README_zh.md)

一个独立的 Discord 主题：**只把窗口控制按钮**换成 WhiteSur / macOS 风格的交通灯。Discord 的其他部分——配色、布局、侧栏、字体、对话框——全部保持原样。

提供两个独立的主题文件：

| 主题文件 | 位置 | 按钮顺序 |
| --- | --- | --- |
| `whitesur-titlebar.theme.css` | 右上角 | 最小化 / 最大化 / 关闭（Discord 原生） |
| `whitesur-titlebar-left.theme.css` | 左上角 | 关闭 / 最小化 / 最大化（macOS / WhiteSur） |

**右侧版本**

![WhiteSur 交通灯在右侧](assets/preview/right.png)

**左侧版本**

![WhiteSur 交通灯在左侧](assets/preview/left.png)

它来自 [WhiteSur for Discord](https://github.com/zzxxchen/WhiteSur-for-Discord) 的标题栏部分，抽成了一个自包含的小主题，可以叠加在任何其他 Discord 主题之上。

## 环境要求

- [Vesktop](https://github.com/Vencord/Vesktop)，并在 **设置 → Vesktop Settings → Discord Titlebar** 中启用 Discord 标题栏。

  窗口按钮位于 Discord 自绘的标题栏里。如果不启用，窗口按钮由系统绘制，主题没有可修改的对象。

## 安装

选择**其中一个**版本，只启用一个。

### 在线主题

在 **设置 → 主题 → 在线主题** 中填入对应版本的 URL：

右侧：

```text
https://raw.githubusercontent.com/zzxxchen/WhiteSur-Titlebar-for-Discord/main/whitesur-titlebar.theme.css
```

左侧：

```text
https://raw.githubusercontent.com/zzxxchen/WhiteSur-Titlebar-for-Discord/main/whitesur-titlebar-left.theme.css
```

### 本地主题

把选中的文件放进 `~/.config/vesktop/themes`，然后在 **设置 → 主题** 中启用。不要同时启用两个版本。

## 配置

两个版本都支持这些按钮变量：

```css
:root {
	/* 用 `none` 隐藏按钮，用 `flex` 显示按钮 */
	--titlebar-close-button: flex;
	--titlebar-maximize-button: flex;
	--titlebar-minimize-button: flex;

	/* 交通灯大小与间距 */
	--titlebar-button-size: 16px;
	--titlebar-button-spacing: 6px;
}
```

左侧版本会把按钮上下居中，并把标题栏其他元素让开：

```css
:root {
	/* 到左边缘的距离 */
	--titlebar-buttons-inset: 8px;

	/* 在 Discord 标题栏内垂直居中 */
	--titlebar-bar-height: 32px;
	--titlebar-buttons-top: calc((var(--titlebar-bar-height) - var(--titlebar-button-size, 16px)) / 2);

	/* 把前进/后退箭头向右移，避开交通灯 */
	--titlebar-nav-offset: 88px;
	--titlebar-nav-top: 0px;

	/* 让 help / inbox 图标离右边缘远一点 */
	--titlebar-trailing-inset: 12px;
}
```

右侧版本会把到右边缘的间距设成与按钮上方间距相同：

```css
:root {
	--titlebar-buttons-right-gap: 8px;
}
```

可以在 `~/.config/vesktop/themes` 里另建一个主题文件覆盖它们，也可以写在 Vesktop 的自定义 CSS 中。

## 原理

主题使用 `[class*="winButton_"]` 这样的属性选择器定位 Discord 生成的窗口按钮类名，因此 Discord 更新类名哈希后依然有效。它只改动窗口按钮本身：隐藏原来的 SVG 和伪元素图标，把 WhiteSur 交通灯图形绘制为按钮背景。右侧版本会给按钮组加一点右边距，使到右边缘的间距与按钮上方的间距一致。

左侧版本用 `position: fixed` 把按钮组从右侧标题栏脱离，在标题栏内垂直居中并放到左边缘，再用 flex `order` 调整按钮顺序；同时把前进/后退箭头向右移，并让 help / inbox 图标离右边缘远一点。它由 `scripts/build-left.py` 从右侧版本生成。

包含窗口聚焦 / 未聚焦、亮色 / 暗色状态。

## 最大化时的还原图标

Discord 的自绘标题栏没有向 CSS 暴露“已最大化”状态：最大化按钮在两种状态下都保持 `aria-label="Maximize"`，SVG 也不变。因此主题用窗口尺寸来判断最大化，并把绿色按钮换成还原图标：

```css
@media (min-width: 1800px) and (min-height: 950px) {
	/* 还原图标 */
}
```

默认断点（`1800 × 950`）针对 1920×1080 屏幕。如果屏幕不同，请调整主题里的这两个值。未最大化但窗口很大时也可能命中；如果出现这种情况，把阈值调高。

## 说明

- Discord 的实验性功能可能改变标题栏 DOM。如果按钮样式失效，欢迎提交 issue。
- 只美化窗口按钮。收件箱、帮助等标题栏图标保持原样。
- 左侧版本中，这些其他标题栏图标仍留在右侧，因此会比原来稍微靠近窗口右边缘。
- 如果左上角被其他插件占用，可以调整 `--titlebar-buttons-inset`（或单轴的 `--titlebar-buttons-top` / `--titlebar-buttons-left`）。
- 主题是纯 CSS，不修改 Discord 的任何文件。

## 卸载

在 **设置 → 主题** 中移除主题（或删除本地文件），然后重新加载 Discord。

## 许可证与署名

以 MIT License 发布。见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。

交通灯 SVG 素材来自 [vinceliuice/WhiteSur-gtk-theme](https://github.com/vinceliuice/WhiteSur-gtk-theme)。WhiteSur 是 vinceliuice 的 GTK 主题，本项目与其无隶属关系。Discord 是 Discord Inc. 的商标，本项目与 Discord 无隶属关系。
