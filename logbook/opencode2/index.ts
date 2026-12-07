import { createLogbook } from './core.mjs'

export default {
  id: 'session-logbook',
  setup: async (context) => createLogbook(context).start(),
}
