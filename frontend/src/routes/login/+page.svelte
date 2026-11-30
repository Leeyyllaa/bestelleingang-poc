<script lang="ts">
	let { form } = $props();
</script>

<h1>Login</h1>

<form method="POST">
	<input type="password" name="passwort" placeholder="Passwort" />
	<button>Anmelden</button>
</form>

{#if form?.fehler}
	<p>{form.fehler}</p>
{/if}