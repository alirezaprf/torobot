import { Box } from "@mui/material";
import SnapShopNew from "./SnapNew";

import React, { FC } from "react";
import SnappTable from "./components/SnappTable";

const TorobPage: FC = () => {
	//Torob List if many else Torob Details
	//Torob New
	return (
		<Box dir="rtl">
			{/* <SnapShopNew /> */}
			<SnappTable />
		</Box>
	);
};

export default TorobPage;
