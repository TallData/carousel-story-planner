// Keep the worksheet usable offline, including from file://.
const fs = require('node:fs')
const base = './skills/carousel-story-planner/'
const source = fs.readFileSync('index.html','utf8')
const generated = [
  'const maps = ' + JSON.stringify(require(base + 'references/maps.json')),
  'const templates = ' + JSON.stringify(require(base + 'references/templates.json')),
  'const schema = ' + JSON.stringify(require(base + 'references/brief.schema.json')),
  require(base + 'scripts/validate.cjs').toString()
].join('\n')
const result = source.replace(/\/\/ BEGIN SKILL[^]*?\/\/ END SKILL/, () => '// BEGIN SKILL\n'+generated+'\n// END SKILL')
if (process.argv.includes('--check')) {
  if (result !== source || !source.includes(generated)) throw Error('Run node sync.cjs')
} else fs.writeFileSync('index.html',result)
