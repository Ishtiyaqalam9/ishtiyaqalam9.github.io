/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./portfolio/templates/**/*.html",
    "./portfolio/**/*.py",
    "./static/js/**/*.js",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', "system-ui", "sans-serif"],
        mono: ['"JetBrains Mono"', "ui-monospace", "monospace"],
      },
    },
  },
  plugins: [],
};
