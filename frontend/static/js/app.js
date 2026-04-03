// API Base URL
const API_URL = 'http://localhost:8000/api';

// Estado global
let currentSection = 'dashboard';

// Inicialización
document.addEventListener('DOMContentLoaded', () => {
    loadStats();
    loadProductos();
    loadVentas();
    loadInventario();
    loadLogistica();
    loadReportes();
    
    // Event listener para el chat
    document.getElementById('chat-form').addEventListener('submit', handleChatSubmit);
});

// Navegación
function showSection(section) {
    // Ocultar todas las secciones
    document.querySelectorAll('.content-section').forEach(el => {
        el.classList.add('hidden');
    });
    
    // Mostrar sección seleccionada
    document.getElementById(`section-${section}`).classList.remove('hidden');
    
    // Actualizar sidebar
    document.querySelectorAll('.sidebar-link').forEach(link => {
        link.classList.remove('active');
    });
    const activeLink = document.querySelector(`.sidebar-link[data-section="${section}"]`);
    if (activeLink) {
        activeLink.classList.add('active');
    }
    
    // Actualizar título
    const titles = {
        'dashboard': 'Dashboard',
        'productos': 'Productos',
        'ventas': 'Ventas',
        'inventario': 'Inventario',
        'logistica': 'Logística',
        'reportes': 'Reportes',
        'chat': 'Chat IA'
    };
    document.getElementById('page-title').textContent = titles[section];
    
    currentSection = section;
    
    // Cargar reportes cuando se selecciona la sección
    if (section === 'reportes') {
        loadReportes();
    }
}

// Cargar estadísticas
async function loadStats() {
    try {
        const response = await fetch(`${API_URL}/stats`);
        const stats = await response.json();
        
        document.getElementById('stat-productos').textContent = stats.total_productos;
        document.getElementById('stat-ventas').textContent = stats.total_ventas;
        document.getElementById('stat-monto').textContent = `$${stats.monto_ventas.toFixed(2)}`;
        document.getElementById('stat-stock-bajo').textContent = stats.stock_bajo;
        
    } catch (error) {
        console.error('Error loading stats:', error);
    }
}

// Cargar productos
async function loadProductos() {
    try {
        const response = await fetch(`${API_URL}/productos`);
        const productos = await response.json();
        
        // Tabla de productos
        const tbody = document.getElementById('productos-tbody');
        tbody.innerHTML = productos.map(p => `
            <tr class="hover:bg-gray-50">
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">${p.id}</td>
                <td class="px-6 py-4 text-sm text-gray-900">
                    <div class="font-medium">${p.nombre}</div>
                    <div class="text-gray-500 text-xs">${p.descripcion || ''}</div>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    <span class="px-2 py-1 bg-blue-100 text-blue-800 rounded-full text-xs">
                        ${p.categoria}
                    </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">$${p.precio.toFixed(2)}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm">
                    <span class="px-2 py-1 ${p.stock < 10 ? 'bg-red-100 text-red-800' : 'bg-green-100 text-green-800'} rounded-full text-xs font-medium">
                        ${p.stock} unidades
                    </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">
                    <button onclick="editProduct(${p.id})" class="text-blue-600 hover:text-blue-800 mr-3">
                        <i class="fas fa-edit"></i>
                    </button>
                    <button onclick="deleteProduct(${p.id})" class="text-red-600 hover:text-red-800">
                        <i class="fas fa-trash"></i>
                    </button>
                </td>
            </tr>
        `).join('');
        
        // Lista en dashboard (últimos 5)
        const list = document.getElementById('productos-list');
        list.innerHTML = productos.slice(0, 5).map(p => `
            <div class="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
                        <i class="fas fa-box text-blue-600"></i>
                    </div>
                    <div>
                        <p class="font-medium text-sm text-gray-800">${p.nombre}</p>
                        <p class="text-xs text-gray-500">${p.categoria}</p>
                    </div>
                </div>
                <div class="text-right">
                    <p class="text-sm font-bold text-gray-800">$${p.precio.toFixed(2)}</p>
                    <p class="text-xs text-gray-500">Stock: ${p.stock}</p>
                </div>
            </div>
        `).join('');
        
    } catch (error) {
        console.error('Error loading productos:', error);
    }
}

// Cargar ventas
async function loadVentas() {
    try {
        const response = await fetch(`${API_URL}/ventas`);
        const ventas = await response.json();
        
        // Tabla de ventas
        const tbody = document.getElementById('ventas-tbody');
        tbody.innerHTML = ventas.map(v => `
            <tr class="hover:bg-gray-50">
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">${v.id}</td>
                <td class="px-6 py-4 text-sm text-gray-900">${v.producto_nombre || 'N/A'}</td>
                <td class="px-6 py-4 text-sm text-gray-900">${v.cliente}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">${v.cantidad}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">$${v.total.toFixed(2)}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">${formatDate(v.fecha_venta)}</td>
            </tr>
        `).join('');
        
        // Lista en dashboard
        const list = document.getElementById('ventas-list');
        list.innerHTML = ventas.slice(0, 5).map(v => `
            <div class="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div class="flex items-center gap-3">
                    <div class="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
                        <i class="fas fa-shopping-cart text-green-600"></i>
                    </div>
                    <div>
                        <p class="font-medium text-sm text-gray-800">${v.cliente}</p>
                        <p class="text-xs text-gray-500">${v.producto_nombre || 'N/A'}</p>
                    </div>
                </div>
                <div class="text-right">
                    <p class="text-sm font-bold text-gray-800">$${v.total.toFixed(2)}</p>
                    <p class="text-xs text-gray-500">${v.cantidad} unidades</p>
                </div>
            </div>
        `).join('');
        
    } catch (error) {
        console.error('Error loading ventas:', error);
    }
}

// Cargar inventario
async function loadInventario() {
    try {
        const response = await fetch(`${API_URL}/inventario`);
        const inventario = await response.json();
        
        const tbody = document.getElementById('inventario-tbody');
        tbody.innerHTML = inventario.map(i => `
            <tr class="hover:bg-gray-50">
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">${i.id}</td>
                <td class="px-6 py-4 text-sm text-gray-900">${i.producto_nombre || 'N/A'}</td>
                <td class="px-6 py-4 text-sm text-gray-500">
                    <span class="px-2 py-1 bg-purple-100 text-purple-800 rounded-full text-xs">
                        ${i.ubicacion}
                    </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">${i.cantidad}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-500">${formatDate(i.fecha_actualizacion)}</td>
            </tr>
        `).join('');
        
    } catch (error) {
        console.error('Error loading inventario:', error);
    }
}

// Cargar logística
async function loadLogistica() {
    try {
        const response = await fetch(`${API_URL}/logistica`);
        const logistica = await response.json();
        
        const tbody = document.getElementById('logistica-tbody');
        tbody.innerHTML = logistica.map(l => `
            <tr class="hover:bg-gray-50">
                <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">${l.id}</td>
                <td class="px-6 py-4 text-sm text-gray-900">${l.producto_nombre || 'N/A'}</td>
                <td class="px-6 py-4 text-sm text-gray-500">${l.tipo}</td>
                <td class="px-6 py-4 text-sm text-gray-500">${l.origen || 'N/A'}</td>
                <td class="px-6 py-4 text-sm text-gray-500">${l.destino || 'N/A'}</td>
                <td class="px-6 py-4 whitespace-nowrap text-sm">
                    <span class="px-2 py-1 ${getEstadoColor(l.estado)} rounded-full text-xs font-medium">
                        ${l.estado}
                    </span>
                </td>
            </tr>
        `).join('');
        
    } catch (error) {
        console.error('Error loading logistica:', error);
    }
}

// Modal nuevo producto
function showAddProductModal() {
    Swal.fire({
        title: 'Nuevo Producto',
        html: `
            <div class="text-left space-y-4">
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Nombre</label>
                    <input id="prod-nombre" class="swal2-input w-full" placeholder="Ej: Laptop HP">
                </div>
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Descripción</label>
                    <textarea id="prod-desc" class="swal2-input w-full" rows="2" placeholder="Descripción del producto"></textarea>
                </div>
                <div>
                    <label class="block text-sm font-medium text-gray-700 mb-1">Categoría</label>
                    <input id="prod-cat" class="swal2-input w-full" placeholder="Ej: Electrónica">
                </div>
                <div class="grid grid-cols-2 gap-4">
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Precio</label>
                        <input id="prod-precio" type="number" step="0.01" class="swal2-input w-full" placeholder="0.00">
                    </div>
                    <div>
                        <label class="block text-sm font-medium text-gray-700 mb-1">Stock</label>
                        <input id="prod-stock" type="number" class="swal2-input w-full" placeholder="0">
                    </div>
                </div>
            </div>
        `,
        showCancelButton: true,
        confirmButtonText: 'Crear',
        cancelButtonText: 'Cancelar',
        confirmButtonColor: '#667eea',
        preConfirm: () => {
            const nombre = document.getElementById('prod-nombre').value;
            const descripcion = document.getElementById('prod-desc').value;
            const categoria = document.getElementById('prod-cat').value;
            const precio = parseFloat(document.getElementById('prod-precio').value);
            const stock = parseInt(document.getElementById('prod-stock').value);
            
            if (!nombre || !categoria || Number.isNaN(precio) || Number.isNaN(stock)) {
                Swal.showValidationMessage('Por favor completa todos los campos');
                return false;
            }
            
            return { nombre, descripcion, categoria, precio, stock };
        }
    }).then(async (result) => {
        if (result.isConfirmed) {
            try {
                const response = await fetch(`${API_URL}/productos`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(result.value)
                });
                
                if (response.ok) {
                    Swal.fire('¡Éxito!', 'Producto creado correctamente', 'success');
                    loadProductos();
                    loadStats();
                } else {
                    throw new Error('Error al crear producto');
                }
            } catch (error) {
                Swal.fire('Error', error.message, 'error');
            }
        }
    });
}

// Modal nueva venta
function showAddVentaModal() {
    // Primero obtener productos disponibles
    fetch(`${API_URL}/productos`)
        .then(res => res.json())
        .then(productos => {
            const productoOptions = productos.map(p => 
                `<option value="${p.id}">${p.nombre} - Stock: ${p.stock}</option>`
            ).join('');
            
            Swal.fire({
                title: 'Nueva Venta',
                html: `
                    <div class="text-left space-y-4">
                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">Producto</label>
                            <select id="venta-producto" class="swal2-input w-full">
                                <option value="">Selecciona un producto</option>
                                ${productoOptions}
                            </select>
                        </div>
                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">Cliente</label>
                            <input id="venta-cliente" class="swal2-input w-full" placeholder="Nombre del cliente">
                        </div>
                        <div>
                            <label class="block text-sm font-medium text-gray-700 mb-1">Cantidad</label>
                            <input id="venta-cantidad" type="number" class="swal2-input w-full" placeholder="0" min="1">
                        </div>
                    </div>
                `,
                showCancelButton: true,
                confirmButtonText: 'Registrar Venta',
                cancelButtonText: 'Cancelar',
                confirmButtonColor: '#10b981',
                preConfirm: () => {
                    const producto_id = parseInt(document.getElementById('venta-producto').value);
                    const cliente = document.getElementById('venta-cliente').value;
                    const cantidad = parseInt(document.getElementById('venta-cantidad').value);
                    
                    if (!producto_id || !cliente || Number.isNaN(cantidad) || cantidad < 1) {
                        Swal.showValidationMessage('Por favor completa todos los campos');
                        return false;
                    }
                    
                    return { producto_id, cliente, cantidad };
                }
            }).then(async (result) => {
                if (result.isConfirmed) {
                    try {
                        const response = await fetch(`${API_URL}/ventas`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify(result.value)
                        });
                        
                        if (response.ok) {
                            Swal.fire('¡Éxito!', 'Venta registrada correctamente', 'success');
                            loadVentas();
                            loadProductos();
                            loadStats();
                        } else {
                            throw new Error('Error al registrar venta');
                        }
                    } catch (error) {
                        Swal.fire('Error', error.message, 'error');
                    }
                }
            });
        });
}

// Chat IA
async function handleChatSubmit(e) {
    e.preventDefault();
    
    const input = document.getElementById('chat-input');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Agregar mensaje del usuario
    addChatMessage(message, 'user');
    input.value = '';
    
    // Mostrar indicador de escritura
    const typingId = addTypingIndicator();
    
    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message })
        });
        
        const result = await response.json();
        
        // Remover indicador
        removeTypingIndicator(typingId);
        
        // Mostrar respuesta de la IA
        addChatMessage(result.response, 'ai', result);
        
    } catch (error) {
        removeTypingIndicator(typingId);
        addChatMessage('Lo siento, hubo un error al procesar tu solicitud.', 'ai');
        console.error('Chat error:', error);
    }
}

function sendChatMessage(message) {
    document.getElementById('chat-input').value = message;
    document.getElementById('chat-form').dispatchEvent(new Event('submit'));
}

function addChatMessage(text, type, data = null) {
    const messagesDiv = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message-${type} rounded-lg p-4 max-w-2xl ${type === 'user' ? 'ml-auto' : ''}`;
    
    let content = `<p class="text-sm whitespace-pre-wrap">${text}</p>`;
    
    // Si hay datos, mostrar tabla
    if (data && data.data && data.data.length > 0) {
        content += '<div class="mt-3 overflow-x-auto">';
        content += '<table class="min-w-full text-sm bg-white rounded">';
        content += '<thead class="bg-gray-100"><tr>';
        
        // Headers
        Object.keys(data.data[0]).forEach(key => {
            content += `<th class="px-3 py-2 text-left text-xs font-medium text-gray-700 uppercase">${key}</th>`;
        });
        content += '</tr></thead><tbody>';
        
        // Rows
        data.data.forEach((row, idx) => {
            content += `<tr class="${idx % 2 === 0 ? 'bg-white' : 'bg-gray-50'}">`;
            Object.values(row).forEach(value => {
                content += `<td class="px-3 py-2 text-gray-900">${value !== null ? value : 'N/A'}</td>`;
            });
            content += '</tr>';
        });
        
        content += '</tbody></table></div>';
        content += `<p class="text-xs text-gray-500 mt-2">${data.rows_count} resultados encontrados</p>`;
    }
    
    messageDiv.innerHTML = content;
    messagesDiv.appendChild(messageDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function addTypingIndicator() {
    const messagesDiv = document.getElementById('chat-messages');
    const typingDiv = document.createElement('div');
    const id = 'typing-' + Date.now();
    typingDiv.id = id;
    typingDiv.className = 'message-ai rounded-lg p-4 max-w-md';
    typingDiv.innerHTML = `
        <div class="typing-indicator">
            <span></span>
            <span></span>
            <span></span>
        </div>
    `;
    messagesDiv.appendChild(typingDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
    return id;
}

function removeTypingIndicator(id) {
    const element = document.getElementById(id);
    if (element) element.remove();
}

// Utilidades
function formatDate(dateString) {
    if (!dateString) return 'N/A';
    const date = new Date(dateString);
    return date.toLocaleDateString('es-PE', { 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
}

function getEstadoColor(estado) {
    const colors = {
        'En tránsito': 'bg-yellow-100 text-yellow-800',
        'Entregado': 'bg-green-100 text-green-800',
        'Pendiente': 'bg-orange-100 text-orange-800',
        'Cancelado': 'bg-red-100 text-red-800'
    };
    return colors[estado] || 'bg-gray-100 text-gray-800';
}

function editProduct(id) {
    Swal.fire('Info', 'Función de edición en desarrollo', 'info');
}

function deleteProduct(id) {
    Swal.fire({
        title: '¿Estás seguro?',
        text: 'Esta acción no se puede deshacer',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#ef4444',
        cancelButtonColor: '#6b7280',
        confirmButtonText: 'Sí, eliminar',
        cancelButtonText: 'Cancelar'
    }).then((result) => {
        if (result.isConfirmed) {
            Swal.fire('Info', 'Función de eliminación en desarrollo', 'info');
        }
    });
}

// Cargar reportes
async function loadReportes() {
    try {
        const response = await fetch(`${API_URL}/reportes?tipo=general`);
        const reportes = await response.json();
        
        // Tarjetas de resumen
        document.getElementById('rep-total-productos').textContent = reportes.total_productos || 0;
        document.getElementById('rep-total-ventas').textContent = reportes.total_ventas || 0;
        document.getElementById('rep-monto-ventas').textContent = `$${(reportes.monto_ventas || 0).toFixed(2)}`;
        document.getElementById('rep-valor-inventario').textContent = `$${(reportes.valor_inventario || 0).toFixed(2)}`;
        
        // Ventas por producto
        const ventasProdTbody = document.getElementById('rep-ventas-producto-tbody');
        if (reportes.ventas_por_producto && reportes.ventas_por_producto.length > 0) {
            ventasProdTbody.innerHTML = reportes.ventas_por_producto.map(v => `
                <tr class="hover:bg-gray-50">
                    <td class="px-4 py-2 text-sm text-gray-900">${v.producto}</td>
                    <td class="px-4 py-2 text-sm text-gray-500">${v.cantidad_vendida}</td>
                    <td class="px-4 py-2 text-sm font-medium text-gray-900">$${v.total_ventas.toFixed(2)}</td>
                </tr>
            `).join('');
        } else {
            ventasProdTbody.innerHTML = '<tr><td colspan="3" class="px-4 py-2 text-center text-gray-500">No hay datos</td></tr>';
        }
        
        // Inventario por categoría
        const invCatTbody = document.getElementById('rep-inventario-categoria-tbody');
        if (reportes.inventario_por_categoria && reportes.inventario_por_categoria.length > 0) {
            invCatTbody.innerHTML = reportes.inventario_por_categoria.map(i => `
                <tr class="hover:bg-gray-50">
                    <td class="px-4 py-2 text-sm text-gray-900">${i.categoria}</td>
                    <td class="px-4 py-2 text-sm text-gray-500">${i.productos}</td>
                    <td class="px-4 py-2 text-sm text-gray-500">${i.stock_total}</td>
                    <td class="px-4 py-2 text-sm font-medium text-gray-900">$${i.valor_total.toFixed(2)}</td>
                </tr>
            `).join('');
        } else {
            invCatTbody.innerHTML = '<tr><td colspan="4" class="px-4 py-2 text-center text-gray-500">No hay datos</td></tr>';
        }
        
        // Top clientes
        const clientesTbody = document.getElementById('rep-clientes-tbody');
        if (reportes.ventas_por_cliente && reportes.ventas_por_cliente.length > 0) {
            clientesTbody.innerHTML = reportes.ventas_por_cliente.map(c => `
                <tr class="hover:bg-gray-50">
                    <td class="px-4 py-2 text-sm text-gray-900">${c.cliente}</td>
                    <td class="px-4 py-2 text-sm text-gray-500">${c.num_compras}</td>
                    <td class="px-4 py-2 text-sm font-medium text-gray-900">$${c.total_compras.toFixed(2)}</td>
                </tr>
            `).join('');
        } else {
            clientesTbody.innerHTML = '<tr><td colspan="3" class="px-4 py-2 text-center text-gray-500">No hay datos</td></tr>';
        }
        
    } catch (error) {
        console.error('Error loading reportes:', error);
    }
}
