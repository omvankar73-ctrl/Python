document.addEventListener("DOMContentLoaded", () => {
	const form = document.querySelector("[data-restaurant-filters]");
	const cards = [...document.querySelectorAll("[data-restaurant-card]")];
	if (!form) return;
	const update = () => {
		const search = form.querySelector("[data-restaurant-search]").value.trim().toLowerCase();
		const cuisine = form.querySelector("[data-cuisine-filter]").value.toLowerCase();
		const rating = Number(form.querySelector("[data-rating-filter]").value || 0);
		const price = form.querySelector("[data-price-filter]").value;
		let visible = 0;
		cards.forEach((card) => {
			const matches = (!search || card.dataset.name.includes(search) || card.dataset.cuisine.includes(search))
				&& (!cuisine || card.dataset.cuisine.includes(cuisine))
				&& Number(card.dataset.rating || 0) >= rating
				&& (!price || card.dataset.price === price);
			card.hidden = !matches;
			if (matches) visible += 1;
		});
		form.querySelector("[data-result-count]").textContent = `${visible} restaurant${visible === 1 ? "" : "s"}`;
		const empty = document.querySelector("[data-restaurant-empty]");
		if (empty) empty.hidden = visible > 0;
	};
	form.addEventListener("input", update);
	form.addEventListener("change", update);
	form.addEventListener("reset", () => requestAnimationFrame(update));
	const queryCuisine = new URLSearchParams(window.location.search).get("cuisine");
	if (queryCuisine) form.querySelector("[data-cuisine-filter]").value = queryCuisine;
	update();
});
