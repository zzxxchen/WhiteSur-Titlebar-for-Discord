# WhiteSur Titlebar for Discord

[English](README.md) | [中文](README_zh.md)

A standalone Discord theme that replaces **only the window control buttons** with WhiteSur / macOS style traffic lights. Everything else — Discord colors, layout, sidebars, fonts and dialogs — is left exactly as it is.

![WhiteSur traffic-light window buttons](assets/preview/buttons-light.png)

This is the titlebar part of [WhiteSur for Discord](https://github.com/zzxxchen/WhiteSur-for-Discord) extracted into a small, self-contained theme, so it can be layered on top of any other Discord theme.

## Requirements

- [Vesktop](https://github.com/Vencord/Vesktop) with **Settings → Vesktop Settings → Discord Titlebar** enabled.

  Discord's custom titlebar is what contains the window buttons. Without it the OS draws native window controls and there is nothing for the theme to style.

- Discord UI language set to **English (US)** is recommended. When the window is maximized, the restore glyph is selected with Discord's `Restore` aria-label.

## Installation

### Online theme

Copy this URL into **Settings → Themes → Online Themes**:

```text
https://raw.githubusercontent.com/zzxxchen/WhiteSur-Titlebar-for-Discord/main/whitesur-titlebar.theme.css
```

### Local theme

Put `whitesur-titlebar.theme.css` into `~/.config/vesktop/themes` and enable it in **Settings → Themes**.

## Configuration

The theme exposes a few CSS variables. Override them in a second theme file in `~/.config/vesktop/themes`, or in Vesktop's custom CSS:

```css
:root {
	/* hide a button with `none`, show it with `flex` */
	--titlebar-close-button: flex;
	--titlebar-maximize-button: flex;
	--titlebar-minimize-button: flex;

	/* traffic light size and gap */
	--titlebar-button-size: 16px;
	--titlebar-button-spacing: 10px;
}
```

The buttons stay on the right, in Discord's native order: minimize, maximize, close.

## How it works

The theme targets Discord's generated window-button classes with attribute selectors such as `[class*="winButton_"]`, so it keeps working when Discord changes the class hashes. Only the window controls are touched: the stock SVG and pseudo-element icon are hidden, and the WhiteSur traffic-light artwork is drawn as the button background.

Focused / unfocused and light / dark variants are included.

## Notes

- Discord experiments can change the titlebar DOM. If the buttons ever stop being styled, please open an issue.
- Only the window buttons are restyled. Inbox, help and other titlebar icons are left alone.
- The theme is pure CSS and does not modify any Discord files.

## Uninstall

Remove the theme from **Settings → Themes** (or delete the local file), then reload Discord.

## License and credits

Released under the MIT License. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

Traffic-light artwork comes from [vinceliuice/WhiteSur-gtk-theme](https://github.com/vinceliuice/WhiteSur-gtk-theme). WhiteSur is a GTK theme by vinceliuice; this project is not affiliated with it. Discord is a trademark of Discord Inc.; this project is not affiliated with Discord.
