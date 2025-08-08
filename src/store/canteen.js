import { ref } from 'vue'

const selectedCanteen = ref(null)

export function useCanteenStore() {
  function setSelectedCanteen(canteen) {
    selectedCanteen.value = canteen
  }

  return {
    selectedCanteen,
    setSelectedCanteen
  }
}
