/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      colors: {
        cocoa: "rgb(46 26 20)",
        blush: "rgb(255 130 140)",
        milk: "rgb(255 247 244)",
        petal: "rgb(255 232 229)"
      },
      fontFamily: {
        gotham: ["var(--font-gotham)", "Arial", "sans-serif"],
        gardens: ["var(--font-gardens)", "Georgia", "serif"]
      },
      boxShadow: {
        bloom: "0 24px 70px rgb(46 26 20 / 0.18)"
      }
    }
  },
  plugins: []
};
