module.exports = {
    theme: {
      extend: {
        colors: {
          'lokai-blue': '#0072CE',
        },
        animation: {
          'latido': 'latido 2s ease-in-out infinite',
        },
        keyframes: {
          latido: {
            '0%, 100%': { transform: 'scale(1)', opacity: '1' },
            '50%': { transform: 'scale(0.95)', opacity: '0.8' },
          }
        }
      }
    }
  }