/** @type {import('tailwindcss').Config} */
module.exports = {
  theme: {
    extend: {
      colors: {
        gimbalabs: {
          teal: '#00DCC8',
          'turquoise-l': '#00DCC8',
          'turquoise-d': '#00C3B4',
          'teal-deep': '#007A6E',
          'dark-blue': '#001E64',
          navy: '#001E64',
          violett: '#9600FF',
          blue: '#0000FF',
          'dark-violett': '#500064',
          cyan: '#69C6C7',
          abyss: '#070E2B',
          cobalt: '#032A79',
          paper: '#F8F7F2',
          ink: '#0F172A',
          amber: '#FBBF24',
          'amber-ink': '#B45309',
        },
      },
      fontFamily: {
        display: ['"Cera Pro"', 'Geist', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        sans: ['"Cera Pro"', 'Geist', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        body: ['Geist', '"Cera Pro"', 'ui-sans-serif', 'system-ui', 'sans-serif'],
        mono: ['"Geist Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
      },
    },
  },
};
