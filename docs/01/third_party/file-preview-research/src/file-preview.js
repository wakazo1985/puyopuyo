/**
 * <file-preview file-id="id-of-file-input"></file-preview>
 *
 * Previews the file selected in a linked <input type="file">.
 * Size and position the host element with CSS; the preview fills it.
 */

const OFFICE_EXTENSIONS = new Set([
  'docx',
  'pptx',
  'xlsx',
  'odt',
  'odp',
  'ods',
  'rtf',
]);

const MARKDOWN_EXTENSIONS = new Set(['md', 'markdown']);
const HTML_EXTENSIONS = new Set(['html', 'htm']);
const JSON_EXTENSIONS = new Set(['json']);
const TEXT_EXTENSIONS = new Set([
  'txt',
  'text',
  'csv',
  'tsv',
  'xml',
  'css',
  'scss',
  'less',
  'js',
  'mjs',
  'cjs',
  'ts',
  'tsx',
  'jsx',
  'jsonc',
  'yml',
  'yaml',
  'toml',
  'ini',
  'log',
  'sh',
  'bash',
  'zsh',
  'py',
  'rb',
  'go',
  'rs',
  'java',
  'c',
  'h',
  'cpp',
  'hpp',
  'cs',
  'php',
  'sql',
  'mdx',
]);

// Whole-file previews (html, markdown, office, JSON pretty-print) must read the
// entire file into memory and run relatively heavy parsing, so refuse anything
// past this size rather than freezing the tab.
const MAX_PREVIEW_BYTES = 25 * 1024 * 1024;

// Plain text is streamed from the start of the file, so large files preview
// their first slice with a truncation notice instead of being rejected.
const TEXT_TRUNCATE_BYTES = 2 * 1024 * 1024;

function formatBytes(bytes) {
  if (!Number.isFinite(bytes)) return '';
  const units = ['B', 'KB', 'MB', 'GB', 'TB'];
  let value = bytes;
  let unit = 0;
  while (value >= 1024 && unit < units.length - 1) {
    value /= 1024;
    unit += 1;
  }
  const rounded = value >= 10 || unit === 0 ? Math.round(value) : Math.round(value * 10) / 10;
  return `${rounded} ${units[unit]}`;
}

const styles = `
:host {
  display: block;
  box-sizing: border-box;
  position: relative;
  overflow: hidden;
  color: #1c1917;
  background: #fafaf9;
  font: 14px/1.45 system-ui, sans-serif;
}

*,
*::before,
*::after {
  box-sizing: border-box;
}

.frame {
  width: 100%;
  height: 100%;
  min-height: inherit;
}

.status,
.unsupported {
  display: grid;
  place-items: center;
  width: 100%;
  height: 100%;
  margin: 0;
  padding: 1.25rem;
  text-align: center;
  color: #57534e;
}

.status[data-kind="error"] {
  color: #9f1239;
}

.status[data-kind="loading"] {
  color: #0f766e;
}

.media,
.iframe,
.pre {
  display: block;
  width: 100%;
  height: 100%;
  border: 0;
  margin: 0;
}

.media {
  object-fit: contain;
  background: #000;
}

img.media {
  background: transparent;
}

.pre {
  padding: 1rem;
  overflow: auto;
  white-space: pre-wrap;
  word-break: break-word;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.875rem;
  background: transparent;
}

.iframe {
  background: #fff;
}

.notice {
  margin: -1rem -1rem 1rem;
  padding: 0.5rem 1rem;
  background: #fef3c7;
  color: #92400e;
  border-bottom: 1px solid #fde68a;
  font-family: system-ui, sans-serif;
  position: sticky;
  top: 0;
}
`;

function extensionOf(filename = '') {
  const base = filename.split(/[\\/]/).pop() || '';
  const dot = base.lastIndexOf('.');
  if (dot <= 0 || dot === base.length - 1) return '';
  return base.slice(dot + 1).toLowerCase();
}

function classifyFile(file) {
  const ext = extensionOf(file.name);
  const type = (file.type || '').toLowerCase();

  if (type.startsWith('image/') || ['png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp', 'avif', 'ico', 'svg'].includes(ext)) {
    return 'image';
  }
  // Trust the MIME type first so an audio-only container (e.g. audio/ogg) isn't
  // forced into a <video> element by an ambiguous extension.
  if (type.startsWith('video/')) return 'video';
  if (type.startsWith('audio/')) return 'audio';
  // `.ogg` is ambiguous; when there's no MIME hint, treat the audio-specific
  // `.oga` as audio and leave bare `.ogg`/`.ogv` as video.
  if (['mp4', 'webm', 'ogg', 'ogv', 'mov', 'm4v'].includes(ext)) {
    return 'video';
  }
  if (['mp3', 'wav', 'oga', 'm4a', 'aac', 'flac'].includes(ext)) {
    return 'audio';
  }
  if (type === 'application/json' || JSON_EXTENSIONS.has(ext)) {
    return 'json';
  }
  if (type === 'text/markdown' || MARKDOWN_EXTENSIONS.has(ext)) {
    return 'markdown';
  }
  if (type === 'text/html' || HTML_EXTENSIONS.has(ext)) {
    return 'html';
  }
  if (type === 'application/pdf' || ext === 'pdf') {
    return 'pdf';
  }
  if (
    OFFICE_EXTENSIONS.has(ext) ||
    type.includes('officedocument') ||
    type.includes('msword') ||
    type.includes('ms-excel') ||
    type.includes('ms-powerpoint') ||
    type.includes('opendocument') ||
    type === 'application/rtf' ||
    type === 'text/rtf'
  ) {
    return 'office';
  }
  if (type.startsWith('text/') || TEXT_EXTENSIONS.has(ext)) {
    return 'text';
  }
  return 'unsupported';
}

export class FilePreview extends HTMLElement {
  static get observedAttributes() {
    return ['file-id'];
  }

  #input = null;
  #objectUrl = null;
  #previewToken = 0;
  #onChange = () => this.#handleChange();
  #onFormReset = () => this.#clearPreview();

  constructor() {
    super();
    this.attachShadow({ mode: 'open' });
    this.shadowRoot.innerHTML = `
      <style>${styles}</style>
      <div class="frame" part="frame">
        <p class="status" data-kind="empty">Select a file to preview</p>
      </div>
    `;
  }

  connectedCallback() {
    this.#bindInput();
  }

  disconnectedCallback() {
    // Invalidate any in-flight async preview so it can't write into the
    // now-detached shadow root after the element leaves the DOM.
    this.#previewToken += 1;
    this.#unbindInput();
    this.#revokeObjectUrl();
  }

  attributeChangedCallback(name, oldValue, newValue) {
    if (name === 'file-id' && oldValue !== newValue) {
      this.#bindInput();
    }
  }

  get fileId() {
    return this.getAttribute('file-id');
  }

  set fileId(value) {
    if (value == null) this.removeAttribute('file-id');
    else this.setAttribute('file-id', value);
  }

  #frame() {
    return this.shadowRoot.querySelector('.frame');
  }

  #setStatus(message, kind = 'empty') {
    this.#revokeObjectUrl();
    const frame = this.#frame();
    frame.replaceChildren();
    const p = document.createElement('p');
    p.className = 'status';
    p.dataset.kind = kind;
    // Announce status changes (loading/error/empty) to assistive tech.
    p.setAttribute('role', kind === 'error' ? 'alert' : 'status');
    p.setAttribute('aria-live', kind === 'error' ? 'assertive' : 'polite');
    p.textContent = message;
    frame.append(p);
  }

  #emit(kind, file) {
    this.dispatchEvent(
      new CustomEvent('file-preview:change', {
        bubbles: true,
        composed: true,
        detail: { kind, file: file ?? null, name: file?.name ?? null },
      }),
    );
  }

  #revokeObjectUrl() {
    if (this.#objectUrl) {
      URL.revokeObjectURL(this.#objectUrl);
      this.#objectUrl = null;
    }
  }

  #createObjectUrl(file) {
    this.#revokeObjectUrl();
    this.#objectUrl = URL.createObjectURL(file);
    return this.#objectUrl;
  }

  #bindInput() {
    this.#unbindInput();
    // attributeChangedCallback can fire during upgrade before the element is
    // connected; defer binding until connectedCallback to avoid a spurious
    // "no input found" state when the input appears later in the document.
    if (!this.isConnected) return;
    const id = this.fileId;
    if (!id) {
      this.#setStatus('Missing file-id attribute', 'error');
      return;
    }

    const input = this.ownerDocument.getElementById(id);
    if (!input || input.tagName !== 'INPUT' || input.type !== 'file') {
      this.#setStatus(`No file input found for id "${id}"`, 'error');
      return;
    }

    this.#input = input;
    input.addEventListener('change', this.#onChange);
    input.form?.addEventListener('reset', this.#onFormReset);

    if (input.files?.length) {
      this.#previewFile(input.files[0]);
    } else {
      this.#setStatus('Select a file to preview');
    }
  }

  #unbindInput() {
    if (!this.#input) return;
    this.#input.removeEventListener('change', this.#onChange);
    this.#input.form?.removeEventListener('reset', this.#onFormReset);
    this.#input = null;
  }

  #handleChange() {
    const file = this.#input?.files?.[0];
    if (!file) {
      this.#clearPreview();
      return;
    }
    this.#previewFile(file);
  }

  #clearPreview() {
    this.#previewToken += 1;
    this.#setStatus('Select a file to preview');
    this.#emit('empty', null);
  }

  #assertPreviewableSize(file) {
    if (file.size > MAX_PREVIEW_BYTES) {
      throw new Error(
        `File is too large to preview (${formatBytes(file.size)}; limit ${formatBytes(MAX_PREVIEW_BYTES)})`,
      );
    }
  }

  async #previewFile(file) {
    const token = ++this.#previewToken;
    const kind = classifyFile(file);
    this.#emit(kind, file);

    try {
      switch (kind) {
        case 'image':
          this.#renderImage(file);
          break;
        case 'video':
          this.#renderMedia(file, 'video');
          break;
        case 'audio':
          this.#renderMedia(file, 'audio');
          break;
        case 'html':
          this.#setStatus('Loading preview…', 'loading');
          await this.#renderHtmlFile(file, token);
          break;
        case 'markdown':
          this.#setStatus('Loading preview…', 'loading');
          await this.#renderMarkdown(file, token);
          break;
        case 'json':
          this.#setStatus('Loading preview…', 'loading');
          await this.#renderJson(file, token);
          break;
        case 'text':
          this.#setStatus('Loading preview…', 'loading');
          await this.#renderText(file, token);
          break;
        case 'pdf':
          this.#renderPdf(file);
          break;
        case 'office':
          this.#setStatus('Loading document preview…', 'loading');
          await this.#renderOffice(file, token);
          break;
        default:
          this.#renderUnsupported(file);
      }
    } catch (error) {
      if (token !== this.#previewToken) return;
      console.error('[file-preview]', error);
      this.#setStatus(error?.message || 'Failed to preview this file', 'error');
      this.#emit('error', file);
    }
  }

  #renderUnsupported(file) {
    this.#revokeObjectUrl();
    const frame = this.#frame();
    frame.replaceChildren();
    const p = document.createElement('p');
    p.className = 'unsupported';
    p.textContent = `Can't preview this file type${file?.name ? `: ${file.name}` : ''}`;
    frame.append(p);
  }

  #renderImage(file) {
    const url = this.#createObjectUrl(file);
    const frame = this.#frame();
    frame.replaceChildren();
    const img = document.createElement('img');
    img.className = 'media';
    img.alt = file.name || 'Selected image';
    img.src = url;
    frame.append(img);
  }

  #renderMedia(file, tagName) {
    const url = this.#createObjectUrl(file);
    const frame = this.#frame();
    frame.replaceChildren();
    const el = document.createElement(tagName);
    el.className = 'media';
    el.controls = true;
    el.preload = 'metadata';
    el.src = url;
    if (tagName === 'video') {
      el.playsInline = true;
    }
    frame.append(el);
  }

  #renderPre(text, notice) {
    this.#revokeObjectUrl();
    const frame = this.#frame();
    frame.replaceChildren();
    const pre = document.createElement('pre');
    pre.className = 'pre';
    if (notice) {
      const banner = document.createElement('div');
      banner.className = 'notice';
      banner.textContent = notice;
      pre.append(banner);
    }
    pre.append(document.createTextNode(text));
    frame.append(pre);
  }

  async #readTextCapped(file) {
    if (file.size > TEXT_TRUNCATE_BYTES) {
      const text = await file.slice(0, TEXT_TRUNCATE_BYTES).text();
      return { text, truncated: true };
    }
    return { text: await file.text(), truncated: false };
  }

  #renderPdf(file) {
    const url = this.#createObjectUrl(file);
    const frame = this.#frame();
    frame.replaceChildren();
    const iframe = document.createElement('iframe');
    iframe.className = 'iframe';
    iframe.title = file.name || 'PDF preview';
    iframe.src = url;
    frame.append(iframe);
  }

  #renderHtmlDocument(html) {
    this.#revokeObjectUrl();
    const frame = this.#frame();
    frame.replaceChildren();
    const iframe = document.createElement('iframe');
    iframe.className = 'iframe';
    iframe.title = 'File preview';
    // allow-scripts: officeparser HTML may include JS.
    // Omit allow-same-origin so preview scripts stay isolated from the host page.
    iframe.setAttribute('sandbox', 'allow-scripts');
    iframe.srcdoc = html;
    frame.append(iframe);
  }

  async #renderHtmlFile(file, token) {
    this.#assertPreviewableSize(file);
    const html = await file.text();
    if (token !== this.#previewToken) return;
    this.#renderHtmlDocument(html);
  }

  async #renderMarkdown(file, token) {
    this.#assertPreviewableSize(file);
    const source = await file.text();
    if (token !== this.#previewToken) return;
    const [{ marked }, { default: DOMPurify }] = await Promise.all([
      import('marked'),
      import('dompurify'),
    ]);
    if (token !== this.#previewToken) return;
    // marked passes embedded raw HTML through untouched, so sanitize before
    // rendering. The iframe sandbox is a second layer of defense.
    const body = DOMPurify.sanitize(marked.parse(source, { async: false }));
    this.#renderHtmlDocument(`<!doctype html><html><head><meta charset="utf-8"><style>
      body { margin: 1rem; font: 16px/1.5 system-ui, sans-serif; color: #1c1917; }
      pre, code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
      pre { overflow: auto; padding: 0.75rem; background: #f5f5f4; }
      img { max-width: 100%; height: auto; }
      table { border-collapse: collapse; }
      th, td { border: 1px solid #d6d3d1; padding: 0.35rem 0.5rem; }
    </style></head><body>${body}</body></html>`);
  }

  async #renderJson(file, token) {
    const { text: source, truncated } = await this.#readTextCapped(file);
    if (token !== this.#previewToken) return;
    if (truncated) {
      // Can't reliably parse a partial document, so show the raw slice.
      this.#renderPre(source, this.#truncationNotice(file));
      return;
    }
    let pretty;
    try {
      pretty = JSON.stringify(JSON.parse(source), null, '\t');
    } catch {
      // Invalid JSON: show the raw text rather than failing the whole preview.
      pretty = source;
    }
    this.#renderPre(pretty);
  }

  async #renderText(file, token) {
    const { text: source, truncated } = await this.#readTextCapped(file);
    if (token !== this.#previewToken) return;
    this.#renderPre(source, truncated ? this.#truncationNotice(file) : undefined);
  }

  #truncationNotice(file) {
    return `Preview truncated — showing the first ${formatBytes(TEXT_TRUNCATE_BYTES)} of ${formatBytes(file.size)}.`;
  }

  async #renderOffice(file, token) {
    this.#assertPreviewableSize(file);
    const { OfficeParser } = await import('officeparser');
    if (token !== this.#previewToken) return;

    const buffer = new Uint8Array(await file.arrayBuffer());
    if (token !== this.#previewToken) return;

    const ext = extensionOf(file.name);
    const options = OFFICE_EXTENSIONS.has(ext) ? { fileType: ext } : undefined;
    const ast = await OfficeParser.parseOffice(buffer, options);
    if (token !== this.#previewToken) return;

    const result = await ast.to('html');
    if (token !== this.#previewToken) return;

    const html = typeof result === 'string' ? result : result?.value;
    if (typeof html !== 'string') {
      throw new Error('Office parser did not return HTML');
    }
    this.#renderHtmlDocument(html);
  }
}

if (!customElements.get('file-preview')) {
  customElements.define('file-preview', FilePreview);
}

export default FilePreview;
