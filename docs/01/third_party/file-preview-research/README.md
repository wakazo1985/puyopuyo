# file-preview

A web component that previews a file selected from a linked `<input type="file">`.

```html
<input id="upload" type="file" />
<file-preview file-id="upload"></file-preview>
```

Size and position `<file-preview>` with your own CSS. The preview fills the host.

## Supported previews

| Kind | Behavior |
| --- | --- |
| Images | `<img>` |
| Video / audio | `<video>` / `<audio>` with controls |
| HTML | Rendered as-is in a sandboxed iframe |
| Markdown | Parsed with [`marked`](https://marked.js.org/), then rendered as HTML |
| JSON | Pretty-printed with `JSON.stringify(data, null, '\t')` |
| Plain text (txt, csv, xml, code, …) | Monospace text |
| PDF | Browser native viewer via blob URL iframe |
| Office (docx, pptx, xlsx, odt, odp, ods, rtf) | Converted to HTML via [`officeparser`](https://officeparser.harshankur.com/) (lazy-loaded) |
| Anything else | Unsupported message |

Parsing stays in the browser. HTML-ish output is shown in an iframe with `sandbox="allow-scripts"` (no `allow-same-origin`), so preview scripts can run while staying isolated from the host page.

## Security model

Previewing a file is not the same as trusting it. Keep these points in mind:

- **HTML, Markdown, and Office previews can execute scripts.** Their output is rendered in an iframe with `sandbox="allow-scripts"` and **no** `allow-same-origin`, so any script runs in an opaque origin isolated from your page (no access to your cookies, storage, or DOM). It cannot reach the host page, but it does run.
- **Markdown is sanitized** with [DOMPurify](https://github.com/cure53/DOMPurify) before rendering, stripping dangerous markup as a first layer of defense; the sandbox is the second.
- **Images, video, audio, and PDF** load via object URLs and don't execute page scripts.
- **Size limits.** Whole-file previews (HTML, Markdown, Office, JSON pretty-print) are capped at 25 MB; larger files show a "too large" message. Plain text over 2 MB is previewed from the start of the file with a truncation notice.

## Usage

```bash
npm install
npm run dev
```

Import the component once:

```js
import 'file-preview';
// or
import './src/file-preview.js';
```

### Attribute

- `file-id` — `id` of the related `<input type="file">`

When the input changes or its form resets, the preview updates or clears.

The input is resolved with `getElementById` within the component's owning document, so the `<input>` and `<file-preview>` must live in the same document tree. Targeting an input inside a different shadow root is not supported.

### Event

The component dispatches a composed, bubbling `file-preview:change` event whenever the preview updates. `event.detail` is `{ kind, file, name }`, where `kind` is one of `image`, `video`, `audio`, `html`, `markdown`, `json`, `text`, `pdf`, `office`, `unsupported`, `empty`, or `error`.

```js
document.querySelector('file-preview').addEventListener('file-preview:change', (e) => {
  console.log(e.detail.kind, e.detail.name);
});
```

## Notes

- `marked`, `officeparser`, and `dompurify` are loaded only when a matching file type is selected.
- Object URLs for media are revoked when the selection changes or the element disconnects.

## Build

`npm run build` produces an ES module bundle in `dist/` (via Vite library mode) with `marked`, `officeparser`, and `dompurify` left external. The package's `main`/`module`/`exports` point at `dist/file-preview.js`; `npm run dev` still serves directly from `src/`.

## History

### 2026-08-12

- Media classification now prefers the file's MIME type, so audio-only `audio/ogg` files no longer render in a `<video>` element (audio-specific `.oga` maps to audio; bare `.ogg`/`.ogv` stay video).
- Markdown output is now sanitized with [DOMPurify](https://github.com/cure53/DOMPurify) before rendering, in addition to the existing iframe sandbox.
- Added size limits: whole-file previews (HTML, Markdown, Office, JSON pretty-print) are capped at 25 MB with a "too large" message, and plain text/JSON over 2 MB is previewed from the start of the file with a truncation notice.
- Added a composed, bubbling `file-preview:change` event carrying `{ kind, file, name }`.
- Status messages now expose `role`/`aria-live` so loading, empty, and error states are announced to assistive tech.
- In-flight async previews are cancelled when the element disconnects, preventing writes into a detached shadow root.
- `file-id` binding is deferred until the element is connected, avoiding a spurious "no input found" state during upgrade.
- Removed the dead `svg` entry from the text-extension list (SVG already previews as an image).
- Documented the security/trust model and the same-document-tree limitation for `file-id`.
- Added a Vite library build in `dist/` (`marked`, `officeparser`, and `dompurify` external) and pointed the package `main`/`module`/`exports` at it.
