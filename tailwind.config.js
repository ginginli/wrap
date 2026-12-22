/** Конфиг для сборки статического CSS: npx tailwindcss -c tailwind.config.js -i assets/input.css -o assets/tailwind.css --minify */
module.exports = {
  darkMode: "class",
  content: ["./**/*.html", "./assets/ads.js", "./assets/analytics.js"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["Inter", "system-ui", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"]
      }
    }
  }
};
