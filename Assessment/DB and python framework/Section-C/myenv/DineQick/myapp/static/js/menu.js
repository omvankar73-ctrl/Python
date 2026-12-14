document.addEventListener("DOMContentLoaded", () => {
	const form = document.querySelector("[data-menu-filters]");
	const cards = [...document.querySelectorAll("[data-menu-item]")];
	if (!form) return;
	const update = () => {
		const search = form.querySelector("[data-food-search]").value.trim().toLowerCase();
		const category = form.querySelector("[data-category-filter]").value.toLowerCase();
		const sort = form.querySelector("[data-menu-sort]").value;
		const visibleCards = cards.filter((card) => {
			const matches = (!search || card.dataset.name.includes(search) || card.dataset.description.includes(search))
				&& (!category || card.dataset.category === category);
			card.hidden = !matches;
			return matches;
		});
		visibleCards.sort((a, b) => sort === "price-asc" ? Number(a.dataset.price) - Number(b.dataset.price) : sort === "price-desc" ? Number(b.dataset.price) - Number(a.dataset.price) : a.dataset.name.localeCompare(b.dataset.name)).forEach((card) => card.parentElement.appendChild(card));
		form.querySelector("[data-menu-result-count]").textContent = `${visibleCards.length} dish${visibleCards.length === 1 ? "" : "es"}`;
		const empty = document.querySelector("[data-menu-empty]");
		if (empty) empty.hidden = visibleCards.length > 0;
	};
	form.addEventListener("input", update);
	form.addEventListener("change", update);
	update();
});
