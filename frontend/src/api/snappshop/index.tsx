import axios from "axios";
import Cookies from "js-cookie"; // Import js-cookie
import { BASE } from "..";

const PANELS_ENDPOINT = BASE + "/api/v1/snappmarket/panels";
const PRODUCTS_ENDPOINT = BASE + "/api/v1/snappmarket/products";
const UPDATE_PRODUCT_ENDPOINT = BASE + "/api/v1/snappmarket/product";

const fetchProducts = async () => {
	try {
		const panels = await fetchPanels();
		console.log("panels ", panels);
		const panel_id = panels[0]._id;

		const response = await axios.get(PRODUCTS_ENDPOINT, {
			params: {
				panel_id: panel_id,
				page_size: 999,
			},
			headers: {
				Authorization: Cookies.get("Authorization"),
			},
		});

		const data = response.data;
		return {
			cols: Object.keys(data[0]),
			rows: data.map((i) => i),
		};
	} catch (error) {
		throw error;
	}
};

const fetchPanels = async () => {
	try {
		const response = await axios.get(PANELS_ENDPOINT, {
			headers: {
				Authorization: Cookies.get("Authorization"),
			},
		});

		const data = response.data;
		return data;
	} catch (error) {
		throw error;
	}
};

const updateProduct = async (panel_id, pid, field, value) => {
	const result = await axios.patch(
		UPDATE_PRODUCT_ENDPOINT,
		{
			[field]: value,
		},
		{
			params: {
				panel_id: panel_id,
				pid: pid,
			},
			headers: {
				Authorization: Cookies.get("Authorization"),
			},
		}
	);
	return result;

};

export { fetchProducts, fetchPanels , updateProduct };
