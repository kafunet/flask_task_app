<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

// Konfiguracja axios: z ciasteczkami i bazowym adresem API
const api = axios.create({
  baseURL: '/api',
  withCredentials: true
})

const notes = ref([])
const error = ref('')

const fetchNotes = async () => {
  error.value = '' // Czyścimy błędy przed pobraniem
  try {
    const response = await api.get('/notes')

    // Upewniamy się, że dostaliśmy tablicę (a nie HTML)
    if (Array.isArray(response.data)) {
      notes.value = response.data
    } else {
      notes.value = []
      error.value = "Otrzymano nieprawidłowy format danych."
    }
  } catch (err) {
    notes.value = [] // Czyścimy tabelę, żeby nie było pustych rekordów

    if (err.response?.status === 401) {
      error.value = "Zostałeś wylogowany. Przejdź do Flaska, aby się zalogować."
    } else {
      error.value = "Wystąpił błąd podczas pobierania notatek."
    }
  }
}



onMounted(() => {
  fetchNotes()
})
</script>

<template>
  <div>
    <h1>Notatki z API (Vue.js)</h1>
    <p v-if="error" style="color: red">{{ error }}</p>

    <ul>
      <li v-for="note in notes" :key="note.id">
        <strong>{{ note.title }}</strong> - {{ note.content }}
      </li>
    </ul>
  </div>
</template>
