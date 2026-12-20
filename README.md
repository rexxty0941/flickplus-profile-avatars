# Flick+ Profile Avatars

A ready-to-integrate library of **88 original square profile illustrations** for Flick+. Every avatar is a self-contained SVG authored for this project; the collection does not reuse streaming-service artwork, scrape Jellyfin servers, or include third-party character assets.

## Browse and integrate

- **Gallery:** https://rexxty0941.github.io/flickplus-profile-avatars/
- **Manifest:** https://raw.githubusercontent.com/rexxty0941/flickplus-profile-avatars/main/manifest/avatars.json
- **Repository:** https://github.com/rexxty0941/flickplus-profile-avatars

The manifest is JSON with a top-level `schema_version`, `count`, and `avatars` array. Each entry has a stable `id`, `name`, `category`, repository-relative `path`, public raw GitHub `image` URL, `format`, `source`, `license`, and `license_url`.

Fetch the catalog from a browser or server:

```js
const response = await fetch(
  "https://raw.githubusercontent.com/rexxty0941/flickplus-profile-avatars/main/manifest/avatars.json"
);
if (!response.ok) throw new Error(`Avatar catalog request failed: ${response.status}`);
const { avatars } = await response.json();
```

Render an avatar with its raw image URL:

```jsx
<img
  src={avatar.image}
  alt={avatar.name}
  width="96"
  height="96"
  loading="lazy"
/>
```

For square display, set equal width and height and use `object-fit: cover`. The SVGs use a `256 × 256` viewBox, scale cleanly at different sizes, and contain no external fonts, scripts, or linked resources. The `image` URLs point at the `main` branch; use `path` for a relative URL when serving the files from your own copy.

## Folders and categories

```text
avatars/
  abstract/       # Abstract avatars
  animals/        # Animals
  animation/      # Animation-inspired original illustrations
  cartoon/        # Cartoon-style characters
  fantasy/        # Fantasy
  gaming/         # Gaming-inspired original characters
  minimalist/     # Minimalist portraits
  original/       # Original illustrated characters
  portraits/      # Cinematic portraits
  scifi/          # Sci-fi
  superheroes/    # Original superhero-inspired characters
manifest/
  avatars.json
tools/
  generate_avatars.py
index.html        # Searchable, filterable preview gallery
```

## Licensing and provenance

All artwork is original project-generated vector illustration, dedicated to the public domain under **CC0 1.0 Universal**. Each manifest entry records the artwork source and CC0 identifier and links to the full license. Attribution is not required by CC0; a credit such as “Flick+ Profile Avatars” is appreciated. No image is represented as public domain merely because it was publicly accessible.

The gallery and generation script are also released under CC0 1.0. No third-party image assets or additional attribution obligations are included. The illustrations are character-style designs, not depictions of existing copyrighted characters or franchises.

## Regenerating the collection

Run `python tools/generate_avatars.py` from a checkout. It writes the SVG collection, JSON manifest, and gallery. The generated images are validated as XML during generation.
