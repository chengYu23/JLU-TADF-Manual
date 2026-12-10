document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.rst-content figure img').forEach((image) => {
    image.loading = 'lazy'
    image.decoding = 'async'
  })

  document.querySelectorAll('.rst-content a[href^="http"]').forEach((link) => {
    link.target = '_blank'
    link.rel = 'noopener noreferrer'
  })
})
