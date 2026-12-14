function renderNavbar() {
	const mount = document.querySelector('[data-navbar]');
	if (!mount) return;
	const urls = window.FRESHBITE_URLS;
	mount.innerHTML = `
		<nav class="navbar" aria-label="Primary navigation">
			<div class="container navbar__inner">
				<a class="navbar__brand" href="${urls.home}" aria-label="FreshBite home">Fresh<span>Bite</span></a>
				<button class="navbar__toggle" type="button" aria-expanded="false" aria-controls="freshbite-menu" data-menu-toggle><span aria-hidden="true">&#9776;</span><span class="sr-only">Open navigation menu</span></button>
				<div class="navbar__menu" id="freshbite-menu" data-menu>
					<a class="navbar__link" href="${urls.home}">Home</a>
					<a class="navbar__link" href="${urls.restaurants}">Restaurants</a>
					<a class="navbar__link" href="${urls.menu}">Menu</a>
					<a class="navbar__link" href="${urls.about}">About</a>
					<a class="navbar__link" href="${urls.contact}">Contact</a>
					<a class="navbar__link" href="${urls.profile}">Profile</a>
					<a class="navbar__link" href="${urls.login}">Login</a>
					<a class="navbar__link" href="${urls.register}">Register</a>
					<a class="navbar__link navbar__cart" href="${urls.cart}">Cart</a>
				</div>
			</div>
		</nav>`;

	const menu = mount.querySelector('[data-menu]');
	const toggle = mount.querySelector('[data-menu-toggle]');
	toggle.addEventListener('click', () => {
		const open = menu.classList.toggle('is-open');
		toggle.setAttribute('aria-expanded', String(open));
		toggle.querySelector('.sr-only').textContent = open ? 'Close navigation menu' : 'Open navigation menu';
	});
	mount.querySelectorAll('.navbar__link').forEach((link) => link.addEventListener('click', () => {
		menu.classList.remove('is-open');
		toggle.setAttribute('aria-expanded', 'false');
	}));
}

function renderFooter() {
	const mount = document.querySelector('[data-footer]');
	if (!mount) return;
	const urls = window.FRESHBITE_URLS;
	mount.innerHTML = `
		<footer class="footer"><div class="container"><div class="footer__grid">
			<div><h2>Fresh<span>Bite</span></h2><p>Good food, thoughtfully delivered to your door.</p></div>
			<div><h3>Quick links</h3><p><a href="${urls.restaurants}">Restaurants</a></p><p><a href="${urls.menu}">Menu</a></p><p><a href="${urls.about}">About us</a></p></div>
			<div><h3>Contact</h3><p><a href="mailto:hello@freshbite.example">hello@freshbite.example</a></p><p><a href="tel:+918000123456">+91 8000 123 456</a></p><p>Mon-Sun, 10am-11pm</p></div>
			<div><h3>Follow along</h3><p>Instagram</p><p>Facebook</p><p>Twitter</p></div>
		</div><div class="footer__bottom"><p>&copy; ${new Date().getFullYear()} FreshBite.</p></div></div></footer>`;
}

document.addEventListener('DOMContentLoaded', () => {
	renderNavbar();
	const menu = document.querySelector('[data-menu]');
	const toggle = document.querySelector('[data-menu-toggle]');
	if (menu && toggle) {
		toggle.addEventListener('click', () => {
			const open = menu.classList.toggle('is-open');
			toggle.setAttribute('aria-expanded', String(open));
		});
		menu.querySelectorAll('.navbar__link').forEach((link) => link.addEventListener('click', () => {
			menu.classList.remove('is-open');
			toggle.setAttribute('aria-expanded', 'false');
		}));
	}
	renderFooter();
});
