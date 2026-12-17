import axios from "axios";

const BASE = "/api/v1/snappmarket";
const PANELS_ENDPOINT = BASE + "/panels";
const PRODUCTS_ENDPOINT = BASE + "/products";
const UPDATE_PRODUCT_ENDPOINT = BASE + "/product";

export interface Product {
	panel_id: string;
	pid: string;
	product_data: { title: string; title_fa: string; product_number: string; thumbnail: string };
	min_price: number;
	max_price: number;
}

const fetchProducts = async () => {
	const panels = await fetchPanels();
	if (!panels.length) return { rows: [] as Product[] };
	const panel_id = panels[0]._id;
	const response = await axios.get<Product[]>(PRODUCTS_ENDPOINT, {
		params: { panel_id, page_size: 100 },
	});
	return { rows: response.data };
};

const fetchPanels = async () => {
	const response = await axios.get<{ _id: string }[]>(PANELS_ENDPOINT);
	return response.data;
};

const updateProduct = async (panel_id: string, pid: string, field: string, value: number) => {
	return axios.patch(
		UPDATE_PRODUCT_ENDPOINT,
		{ [field]: value },
		{ params: { panel_id, pid }, timeout: 8000 }
	);
};

export { fetchProducts, fetchPanels, updateProduct };
