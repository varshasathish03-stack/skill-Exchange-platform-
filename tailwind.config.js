/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        apricot: '#f6b183',
        sage: '#799b74',
        clay: '#b7654c',
        cream: '#fdf8f2',
      },
    },
  },
  plugins: [],
};
