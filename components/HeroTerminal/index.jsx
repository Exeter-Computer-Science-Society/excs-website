const LINE = "COMPUTER SCIENCE SOCIETY"

export function HeroTerminal() {
	return (
		<div className="hero-terminal">
			<p className="hero-terminal__host" aria-hidden="true">excs@exeter:~</p>
			<p className="hero-terminal__line">
				<span className="hero-terminal__prompt" aria-hidden="true">&gt;</span>
				<span className="hero-terminal__slot">
					<span className="hero-terminal__reserve" aria-hidden="true">{LINE}</span>
					<span className="hero-terminal__typed">{LINE}</span>
				</span>
			</p>
		</div>
	)
}
