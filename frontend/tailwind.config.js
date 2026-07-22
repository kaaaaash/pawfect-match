/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        paw: {
          50: '#F9F8F7',
          100: '#F0EFED',
          accent: '#2783DE',
          accentSoft: '#E5F2FC',
          ink: '#2C2C2B',
          sub: '#7D7A75',
        },
      },
      fontFamily: {
        sans: ['-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'Helvetica', 'Arial', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
