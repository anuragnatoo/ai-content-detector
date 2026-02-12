<template>
  <div class="app-container">
    <h1>Check Whether Content is AI Generated</h1>
    <textarea v-model="text" rows="8" placeholder="Paste text here..."></textarea>
    <button @click="analyze" :disabled="loading">{{ loading ? 'Analyzing...' : 'Check Credibility' }}</button>

    <div v-if="result" class="result">
      <h3>Result</h3>
      <p :class="resultClass">{{ result }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const text = ref('')
const result = ref('')
const loading = ref(false)

// Use environment variable - set this in build/dev env
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/analyze'

function resultClassText(label) {
  if (label === 'AI-generated') return 'ai'
  if (label === 'Human-written & AI-refined') return 'refined'
  return 'human'
}

function resultClass() {
  return resultClassText(result.value)
}

async function analyze() {
  if (!text.value.trim()) {
    result.value = 'Please enter text.'
    return
  }
  loading.value = true
  result.value = ''
  try {
    const res = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text: text.value })
    })
    const data = await res.json()
    result.value = data.result
  } catch (e) {
    console.error(e)
    result.value = 'Error calling API.'
  } finally {
    loading.value = false
  }
}
</script>

<style>
body { font-family: system-ui, sans-serif; background: #f8fafc; }
.app-container { max-width: 720px; margin: 32px auto; padding: 24px; background: white; border-radius: 8px; box-shadow: 0 6px 18px rgba(0,0,0,0.06); }
textarea { width: 100%; padding: 12px; border-radius: 6px; border: 1px solid #e2e8f0; resize: vertical; margin-bottom: 12px; }
button { padding: 10px 16px; background: #0366d6; color: white; border: none; border-radius: 6px; cursor: pointer; }
.result { margin-top: 16px; }
.ai { color: #b91c1c; font-weight: 600; }
.refined { color: #075985; font-weight: 600; }
.human { color: #16a34a; font-weight: 600; }
</style>
