document.addEventListener('DOMContentLoaded', () => {
  document.documentElement.classList.add('docs-ready')
  if (window.location.pathname.endsWith('/overview.html')) {
    document.body.classList.add('page-overview')
  }

  document.querySelectorAll('.rst-content a[href^="http"]').forEach((link) => {
    link.target = '_blank'
    link.rel = 'noopener noreferrer'
  })
})
