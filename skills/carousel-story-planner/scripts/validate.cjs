// The worksheet embeds this function. Supports the subset used in brief.schema.json.
function validate(brief, schema, maps) {
  function check(value, rule, path) {
    const fail = () => { throw new Error('Invalid or missing ' + path) }
    if (rule.enum && !rule.enum.includes(value)) fail()
    if ('const' in rule) {
      if (value !== rule.const) fail()
    } else if (rule.type === 'array') {
      if (!Array.isArray(value) || value.length < rule.minItems || value.length > rule.maxItems) fail()
      value.forEach((item, i) => check(item, rule.items, path + '[' + i + ']'))
    } else if (rule.type === 'object') {
      if (!value || typeof value !== 'object' || Array.isArray(value)) fail()
      if (Object.keys(value).some(key => !Object.hasOwn(rule.properties, key))) fail()
      for (const key of rule.required) check(value[key], rule.properties[key], path + '.' + key)
      for (const key of Object.keys(value)) {
        if (!rule.required.includes(key)) check(value[key], rule.properties[key], path + "." + key)
      }
    } else if (typeof value !== rule.type || (rule.pattern && !new RegExp(rule.pattern).test(value))) fail()
  }
  check(brief, schema, 'brief')
  brief.slides.forEach(({role, format}, i) => {
    const expected = maps[brief.slides.length][i]
    if (role !== expected[0] || format !== expected[1]) throw new Error('Check role and format on slide ' + (i + 1))
  })
}

module.exports = validate
if (require.main === module) {
  const brief = JSON.parse(require('node:fs').readFileSync(process.argv[2], 'utf8'))
  validate(brief, require('../references/brief.schema.json'), require('../references/maps.json'))
  console.log('Valid carousel brief')
}
