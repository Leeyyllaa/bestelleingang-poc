<script lang="ts">
	import { onMount } from 'svelte';

	let nachricht = $state('lade ...');
	let bestellungen = $state<any[]>([]);
	let kpis = $state<any>({ bestellungen_heute: 0, gesamt: 0, fehlerquote: 0 });

	async function ladeDaten() {
		const antwort = await fetch('http://127.0.0.1:8000/');
		const daten = await antwort.json();
		nachricht = daten.nachricht;

		const antwort2 = await fetch('http://127.0.0.1:8000/bestellungen');
		bestellungen = await antwort2.json();

		const antwort3 = await fetch('http://127.0.0.1:8000/kpis');
		kpis = await antwort3.json();
	}

	async function neueBestellung() {
		await fetch('http://127.0.0.1:8000/bestellungen', { method: 'POST' });
		await ladeDaten();
	}

	onMount(ladeDaten);
</script>

<h1>Bestell-Dashboard</h1>
<p>{nachricht}</p>

<button onclick={neueBestellung}>Neue Bestellung</button>

<div class="kacheln">
	<div class="kachel">
		<p>Bestellungen heute</p>
		<strong>{kpis.bestellungen_heute}</strong>
	</div>
	<div class="kachel">
		<p>Fehlerquote</p>
		<strong>{kpis.fehlerquote} %</strong>
	</div>
</div>

<table>
	<thead>
		<tr>
			<th>ID</th>
			<th>Bestellnummer</th>
			<th>Kunde</th>
			<th>Status</th>
			<th>Fehlergrund</th>
			<th>Auftragsnummer</th>
		</tr>
	</thead>
	<tbody>
		{#each bestellungen as b}
			<tr>
				<td>{b.id}</td>
				<td>{b.bestellnummer}</td>
				<td>{b.kundenname}</td>
				<td>{b.status}</td>
				<td>{b.fehlergrund}</td>
				<td>{b.auftragsnummer}</td>
			</tr>
		{/each}
	</tbody>
</table>