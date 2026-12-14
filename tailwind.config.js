/** Конфиг для сборки статического CSS: npx tailwindcss -c tailwind.config.js -i assets/input.css -o assets/tailwind.css --minify */
module.exports = {
  darkMode: "class",
  content: ["./index.html", "./en/index.html", "./assets/ads.js", "./404.html"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"]
      }
    }
  }
};
