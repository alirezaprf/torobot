import axios from "axios";
import Cookies from "js-cookie"; // Import js-cookie

const fetchProducts = async (panel_id) => {
	try {
		console.log("request");
		const response = await axios.get("/api/v1/snappmarket/products", {
			params: {
				panel_id: panel_id,
			},
			headers:{
                Authorization : Cookies.get("Authorization")
            },
		});
        
		const data = response.data;
		return {
			cols: Object.keys(data[0].product_data),
			rows: data.map(i => i.product_data),
		};
	} catch (error) {
		throw error;
	}
};

export { fetchProducts };
