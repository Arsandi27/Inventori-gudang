// Persistent Sidebar Dropdown Functionality
// This script allows sidebar dropdowns to remain open across page refreshes and navigation

function toggleMenu(element) {
    const parent = element.parentElement;
    parent.classList.toggle('open');

    // Close other open dropdowns
    document.querySelectorAll('.dropdown').forEach(drop => {
        if (drop !== parent) {
            drop.classList.remove('open');
        }
    });

    // Save dropdown state to localStorage
    saveDropdownState();
}

// Function to save dropdown state to localStorage
function saveDropdownState() {
    const dropdowns = document.querySelectorAll('.dropdown');
    const openDropdowns = [];
    
    dropdowns.forEach((dropdown, index) => {
        if (dropdown.classList.contains('open')) {
            openDropdowns.push(index);
        }
    });
    
    localStorage.setItem('sidebarDropdownState', JSON.stringify(openDropdowns));
}

// Function to restore dropdown state from localStorage
function restoreDropdownState() {
    const savedState = localStorage.getItem('sidebarDropdownState');
    if (savedState) {
        const openDropdowns = JSON.parse(savedState);
        const dropdowns = document.querySelectorAll('.dropdown');
        
        openDropdowns.forEach(index => {
            if (dropdowns[index]) {
                dropdowns[index].classList.add('open');
            }
        });
    }
}

// Function to automatically open dropdown based on current page
function openDropdownForCurrentPage() {
    const currentPath = window.location.pathname;
    const dropdowns = document.querySelectorAll('.dropdown');
    
    // Define which dropdown should be open for each page
    const pageDropdownMap = {
        '/dashboard/': 0, // Dashboard
        '/barang/tambah/': 0, // Tambah Data
        '/supplier/': 0, // Tambah Data
        '/quality/': 0, // Tambah Data
        '/produksi/': 0, // Tambah Data
        '/daftar-barang/': 1, // Daftar Data
        '/daftar-supplier/': 1, // Daftar Data
        '/daftar-quality/': 1, // Daftar Data
        '/daftar-produksi/': 1, // Daftar Data
        '/barang-masuk/tambah/': 2, // Tambah Transaksi
        '/barangkeluar/tambah/': 2, // Tambah Transaksi
        '/hasil-produksi/tambah/': 2, // Tambah Transaksi
        '/barang-masuk/': 3, // Rekap Harian
        '/barangkeluar/': 3, // Rekap Harian
        '/hasil-produksi/': 3, // Rekap Harian
        '/rekap-barang-masuk/': 4, // Rekap Bulanan
        '/rekap-barang-keluar/': 4, // Rekap Bulanan
        '/rekap-hasil-produksi/': 4, // Rekap Bulanan
        '/rekap-penjualan/': 4, // Rekap Bulanan
        '/stok-proses/': 5, // Stock
        '/Stock/': 5, // Stock
        '/stok-hasil-produksi/': 5, // Stock
        '/register-user/': 6, // Akun
    };
    
    // Find matching dropdown for current page
    for (const [path, dropdownIndex] of Object.entries(pageDropdownMap)) {
        if (currentPath.includes(path)) {
            if (dropdowns[dropdownIndex]) {
                dropdowns[dropdownIndex].classList.add('open');
                break;
            }
        }
    }
}

// Function to clear saved dropdown state (useful for reset)
function clearDropdownState() {
    localStorage.removeItem('sidebarDropdownState');
}

// Initialize persistent dropdown functionality
document.addEventListener('DOMContentLoaded', function() {
    // First restore saved state
    restoreDropdownState();
    
    // Then open dropdown for current page if no saved state
    const savedState = localStorage.getItem('sidebarDropdownState');
    if (!savedState) {
        openDropdownForCurrentPage();
    }
});

// Optional: Add keyboard shortcut to clear saved state (Ctrl+Shift+R)
document.addEventListener('keydown', function(e) {
    if (e.ctrlKey && e.shiftKey && e.key === 'R') {
        clearDropdownState();
        console.log('Dropdown state cleared. Refresh the page to see changes.');
    }
}); 