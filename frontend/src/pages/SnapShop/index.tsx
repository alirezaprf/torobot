import React, { FC, useState } from "react";
import { Layers3, Languages, Search, PencilLine } from "lucide-react";
import SnappTable from "./components/SnappTable";
import "./catalogue.css";

const TorobPage: FC = () => {
	const [fa, setFa] = useState(localStorage.getItem("lang") === "fa");
	const [search, setSearch] = useState("");
	return (
		<div dir={fa ? "rtl" : "ltr"} lang={fa ? "fa" : "en"}>
			<header><nav>
				<b><Layers3 size={25} /> Torobot</b>
				<span className="store">{fa ? "فروشگاه آزمایشی" : "Demo store"}</span>
				<button onClick={() => {
					localStorage.setItem("lang", fa ? "en" : "fa");
					setFa(!fa);
					setSearch("");
				}}><Languages size={17} />{fa ? "English" : "فارسی"}</button>
			</nav></header>
			<main>
				<div className="toolbar">
					<div>
						<h1>{fa ? "فهرست محصولات" : "Product catalogue"}</h1>
						<p>{fa ? "برای تغییر قیمت روی آن دوبار کلیک کنید. مبالغ به تومان هستند." :
							"Double-click a price to edit it. All prices are in tomans."}</p>
					</div>
					<label><Search size={18}/><input type="search" value={search}
						aria-label={fa ? "جستجو" : "Search products"}
						placeholder={fa ? "جستجوی نام یا کد محصول" : "Search by name or code"}
						onChange={e => setSearch(e.target.value)}/></label>
				</div>
				<SnappTable key={String(fa)} fa={fa} search={search} />
				<footer><PencilLine size={15}/>{fa ? "تغییرات فقط در پایگاه داده محلی ذخیره می‌شوند." :
					"Edits are saved to the local catalogue only."}</footer>
			</main>
		</div>
	);
};

export default TorobPage;
