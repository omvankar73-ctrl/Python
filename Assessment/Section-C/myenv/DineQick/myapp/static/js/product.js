document.addEventListener("DOMContentLoaded", () => {
	const quantity = document.querySelector("[data-product-quantity]");
	if (!quantity) return;
	document.querySelector("[data-quantity-decrease]")?.addEventListener("click", () => {
		quantity.value = Math.max(Number(quantity.min || 1), Number(quantity.value || 1) - 1);
	});
	document.querySelector("[data-quantity-increase]")?.addEventListener("click", () => {
		quantity.value = Math.min(Number(quantity.max || 20), Number(quantity.value || 1) + 1);
	});
});
