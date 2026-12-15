import Link from "next/link"

// Same tree as scripts/ascii_tree.py. Spaces are the gaps snow shows through.
const TREE = [
	"*",
	"/ \\",
	"/* *\\",
	"/+o o+\\",
	"/~*o*o*~\\",
	"/ * * \\",
	"/*+ o +*\\",
	"/o*+ * +*o\\",
	"/*o*+ @ +*o*\\",
	"/~*o*~*o*~*o*~\\",
	"/  * + *  \\",
	"/* o* * *o *\\",
	"/+* @* o *@ *+\\",
	"/o+* o* @ *o *+o\\",
	"/+*o* +* * *+ *o*+\\",
	"/~*~*~*~*~o~*~*~*~*~\\",
	"/   *     *   \\",
	"/*  +*  o  *+  *\\",
	"/+* o*@* * *@*o *+\\",
	"/*+* @*o* + *o*@ *+*\\",
	"/+o*+ o*+* @ *+*o +*o+\\",
	"/*+o* +*@* * *@*+ *o+*\\",
	"/~*~*~*~*~*~o~*~*~*~*~*~\\",
	"|||||||",
	"|||||||",
	"[=======]",
]

const GREETING = "Merry Christmas from EXCS"
const LIGHTS = ["#ff5d73", "#ffd166", "#5efe00", "#7ee7ff", "#e879f9", "#fff4c8"]
const SNOW = [".", ".", ".", "*", "+"]

function flakes(count) {
	return Array.from({ length: count }, (_, i) => ({
		id: i,
		char: SNOW[i % SNOW.length],
		left: (i * 37 + (i % 4) * 3) % 100,
		delay: -((i * 0.61) % 11),
		duration: 7.5 + (i % 6) * 1.35,
		size: 11 + (i % 5) * 3,
		opacity: 0.38 + (i % 4) * 0.12,
		drift: `${(i % 2 === 0 ? 1 : -1) * (8 + (i % 5) * 6)}px`,
	}))
}

function cellClass(row, ch) {
	const branch = row.includes("/")
	if (!branch && ch === "*") return "xmas-star"
	if (ch === "*" || ch === "+") return "xmas-light"
	if (ch === "o") return "xmas-ornament xmas-ornament--gold"
	if (ch === "@") return "xmas-ornament xmas-ornament--red"
	if (ch === "~") return "xmas-tinsel"
	if (ch === "[" || ch === "]" || ch === "=") return "xmas-trunk"
	if (ch === "|") return branch ? "xmas-branch" : "xmas-trunk"
	if (ch === "/" || ch === "\\") return "xmas-branch"
	return ""
}

function TreeArt() {
	let light = 0
	let trim = 0
	return (
		<pre className="xmas-tree" aria-hidden="true">
			{TREE.map((row, r) => (
				<span className="xmas-row" key={r}>
					{Array.from(row).map((ch, c) => {
						const name = cellClass(row, ch)
						if (!name || ch === " ") return <span key={c}>{ch}</span>
						if (name === "xmas-light") {
							const i = light++
							return (
								<span
									key={c}
									className={name}
									style={{
										color: LIGHTS[i % LIGHTS.length],
										animationDelay: `${-((i * 0.19) % 2.1)}s`,
										animationDuration: `${1.15 + (i % 5) * 0.32}s`,
									}}
								>
									{ch}
								</span>
							)
						}
						if (name.startsWith("xmas-ornament") || name === "xmas-tinsel") {
							const i = trim++
							return (
								<span
									key={c}
									className={name}
									style={{ animationDelay: `${-((i * 0.13) % 1.8)}s` }}
								>
									{ch}
								</span>
							)
						}
						return (
							<span key={c} className={name}>
								{ch}
							</span>
						)
					})}
				</span>
			))}
		</pre>
	)
}

function Greeting({ moreLink }) {
	return (
		<div className="xmas-greet">
			<p className="xmas-cmd">
				<span className="xmas-prompt" aria-hidden="true">
					&gt;
				</span>
				<span className="xmas-slot">
					<span className="xmas-reserve" aria-hidden="true">
						{GREETING}
					</span>
					<span className="xmas-typed">{GREETING}</span>
				</span>
			</p>
			<p className="xmas-sub">Happy Holidays, see you in 2027</p>
			<p className="xmas-sub xmas-sub--late">
				<Link href="https://exehacks.excs.uk" target="_blank" rel="noopener noreferrer">
					ExeHacks · 6–7 March 2027
				</Link>
			</p>
			{moreLink ? (
				<p className="xmas-more">
					<Link href="/christmas">Open the full-screen tree</Link>
				</p>
			) : null}
		</div>
	)
}

export function ChristmasTree({ variant = "card" }) {
	const stage = variant === "stage"
	const scene = (
		<div className={stage ? "xmas-scene xmas-scene--stage" : "xmas-scene xmas-scene--card"}>
			<div className="xmas-snow" aria-hidden="true">
				{flakes(stage ? 54 : 20).map((flake) => (
					<span
						key={flake.id}
						className="xmas-snowflake"
						style={{
							left: `${flake.left}%`,
							animationDelay: `${flake.delay}s`,
							animationDuration: `${flake.duration}s`,
							fontSize: `${flake.size}px`,
							opacity: flake.opacity,
							"--drift": flake.drift,
						}}
					>
						{flake.char}
					</span>
				))}
			</div>
			{stage ? (
				<p className="xmas-host" aria-hidden="true">
					excs@exeter:~/christmas
				</p>
			) : null}
			<TreeArt />
			<Greeting moreLink={!stage} />
		</div>
	)

	if (stage) return scene

	return (
		<section className="xmas-card" id="christmas" aria-label="Christmas greeting from EXCS">
			<div className="xmas-card__bar">
				<span className="xmas-card__dots" aria-hidden="true">
					<i />
					<i />
					<i />
				</span>
				<span className="xmas-card__title">excs@exeter:~/christmas</span>
			</div>
			{scene}
		</section>
	)
}
