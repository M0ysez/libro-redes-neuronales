// Cargar código de las APIs
document.addEventListener('DOMContentLoaded', function() {
    // Tabs de código
    const tabBtns = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');

    tabBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const lang = this.getAttribute('data-lang');
            
            // Remover clase active de todos
            tabBtns.forEach(b => b.classList.remove('active'));
            tabContents.forEach(t => t.classList.remove('active'));
            
            // Agregar clase active
            this.classList.add('active');
            document.getElementById(lang).classList.add('active');
            
            // Cargar código desde API
            loadCode(lang);
        });
    });
    
    // Cargar código Python por defecto
    loadCode('python');
});

function loadCode(lang) {
    const apiMap = {
        'python': '/api/codigo/python/',
        'matlab': '/api/codigo/matlab/',
        'cpp': '/api/codigo/cpp/'
    };
    
    fetch(apiMap[lang])
        .then(response => response.json())
        .then(data => {
            document.getElementById(lang + '-code').textContent = data.codigo;
            // Highlight de sintaxis (opcional)
            if (window.Prism) {
                Prism.highlightAllUnder(document.getElementById(lang));
            }
        })
        .catch(error => console.error('Error:', error));
}