<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const apiStatus = ref<string>('Connexion en cours...')

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:8000/health')
    apiStatus.value = `✅ API OK — ${response.data.status} v${response.data.version}`
  } catch (error) {
    apiStatus.value = '❌ Impossible de contacter l\'API'
  }
})
</script>

<template>
  <div>
    <h1>VérifLFI</h1>
    <p>{{ apiStatus }}</p>
  </div>
</template>
