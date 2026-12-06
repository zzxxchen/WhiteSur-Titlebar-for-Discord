# WhiteSur Titlebar for Discord

[English](README.md) | [中文](README_zh.md)

A standalone Discord theme that replaces **only the window control buttons** with WhiteSur / macOS style traffic lights. Everything else — Discord colors, layout, sidebars, fonts and dialogs — is left exactly as it is.

Two independent variants are provided:

| Theme file | Position | Button order |
| --- | --- | --- |
| `whitesur-titlebar.theme.css` | top-right | minimize / maximize / close (Discord native) |
| `whitesur-titlebar-left.theme.css` | top-left | close / minimize / maximize (macOS / WhiteSur) |

**Right variant**

![WhiteSur traffic lights on the right](assets/preview/right.png)

**Left variant**

![WhiteSur traffic lights on the left](assets/preview/left.png)

This is the titlebar part of [WhiteSur for Discord](https://github.com/zzxxchen/WhiteSur-for-Discord) extracted into a small, self-contained theme, so it can be layered on top of any other Discord theme.

## Requirements

- [Vesktop](https://github.com/Vencord/Vesktop) with **Settings → Vesktop Settings → Discord Titlebar** enabled.

  Discord's custom titlebar is what contains the window buttons. Without it the OS draws native window controls and there is nothing for the theme to style.

## Installation

Pick **one** variant and enable only that one.

### Online theme

Copy the URL of the variant you want into **Settings → Themes → Online Themes**:

Right:

```text
https://raw.githubusercontent.com/zzxxchen/WhiteSur-Titlebar-for-Discord/main/whitesur-titlebar.theme.css
```

Left:

```text
https://raw.githubusercontent.com/zzxxchen/WhiteSur-Titlebar-for-Discord/main/whitesur-titlebar-left.theme.css
```

### Local theme

Put the chosen file into `~/.config/vesktop/themes` and enable it in **Settings → Themes**. Do not enable both variants at the same time.

## Configuration

Both variants expose the same button controls:

```css
:root {
	/* hide a button with `none`, show it with `flex` */
	--titlebar-close-button: flex;
	--titlebar-maximize-button: flex;
	--titlebar-minimize-button: flex;

	/* traffic light size and gap */
	--titlebar-button-size: 16px;
	--titlebar-button-spacing: 6px;
}
```

The left variant vertically centers the buttons and keeps the rest of the titlebar clear:

```css
:root {
	/* distance from the left edge */
	--titlebar-buttons-inset: 8px;

	/* vertical centering inside Discord's titlebar */
	--titlebar-bar-height: 32px;
	--titlebar-buttons-top: calc((var(--titlebar-bar-height) - var(--titlebar-button-size, 16px)) / 2);

	/* move the back/forward arrows right, clear of the traffic lights */
	--titlebar-nav-offset: 88px;
	--titlebar-nav-top: 0px;

	/* keep the help/inbox icons away from the right edge */
	--titlebar-trailing-inset: 12px;
}
```

The right variant sets the gap to the right edge to match the gap above the buttons:

```css
:root {
	--titlebar-buttons-right-gap: 8px;
}
```

Override these in a second theme file in `~/.config/vesktop/themes`, or in Vesktop's custom CSS.

## How it works

The theme targets Discord's generated window-button classes with attribute selectors such as `[class*="winButton_"]`, so it keeps working when Discord changes the class hashes. Only the window controls are touched: the stock SVG and pseudo-element icon are hidden, and the WhiteSur traffic-light artwork is drawn as the button background. In the right variant the button group gets a small right margin so the horizontal gap matches the gap above the buttons.

The left variant uses `position: fixed` to detach the button group from the right-anchored titlebar, vertically centers it in the titlebar and places it at the left edge, then reorders the buttons with flex `order`. It also shifts the back/forward arrows right and insets the help/inbox icons. It is generated from the right variant by `scripts/build-left.py`.

Focused / unfocused and light / dark variants are included.

## Restore icon when maximized

Discord's custom titlebar does not expose the maximized state to CSS: the maximize button keeps `aria-label="Maximize"` and the same SVG in both states. The theme therefore detects a maximized window from the viewport size and swaps the green button to the restore icon:

```css
@media (min-width: 1800px) and (min-height: 950px) {
	/* restore icon */
}
```

The default breakpoints (`1800 × 950`) target a 1920×1080 screen. If your screen differs, adjust the two values in the theme. A very large window that is not maximized can also match; if that happens, raise the thresholds.

## Notes

- Discord experiments can change the titlebar DOM. If the buttons ever stop being styled, please open an issue.
- Only the window buttons are restyled. Inbox, help and other titlebar icons are left alone.
- In the left variant those other icons stay on the right, so they sit slightly closer to the window edge where the buttons used to be.
- If another plugin occupies the top-left corner, adjust `--titlebar-buttons-inset` (or the per-axis `--titlebar-buttons-top` / `--titlebar-buttons-left`).
- The theme is pure CSS and does not modify any Discord files.

## Uninstall

Remove the theme from **Settings → Themes** (or delete the local file), then reload Discord.

## License and credits

Released under the MIT License. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Traffic-light artwork comes from [vinceliuice/WhiteSur-gtk-theme](https://github.com/vinceliuice/WhiteSur-gtk-theme). WhiteSur is a GTK theme by vinceliuice; this project is not affiliated with it. Discord is a trademark of Discord Inc.; this project is not affiliated with Discord.
