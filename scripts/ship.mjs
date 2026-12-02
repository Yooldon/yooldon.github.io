/**
 * 一条命令发布：构建自检 → git add -A → commit → push
 *
 *   pnpm ship                  # 自动用时间当提交说明
 *   pnpm ship "note: 缓存"     # 自定义说明
 *   pnpm ship --no-check       # 跳过构建自检（明知构建有问题但必须推时用）
 *
 * 构建自检会先跑一次 vitepress build：
 *   - 通过：继续提交推送（相当于提前跑一遍 CI）
 *   - 失败：打印报错，什么都不提交，线上不会变
 */

import { execFileSync, spawnSync } from 'node:child_process'

const rawArgs = process.argv.slice(2)
const skipCheck = rawArgs.includes('--no-check')
const args = rawArgs.filter((arg) => arg !== '--no-check')

const message =
  args.join(' ').trim() || `notes: ${new Date().toLocaleString('zh-CN', { hour12: false })}`

function run(command, commandArgs, options = {}) {
  return execFileSync(command, commandArgs, { encoding: 'utf8', ...options })
}

function step(label) {
  console.log(`\n▶ ${label}`)
}

try {
  run('git', ['rev-parse', '--is-inside-work-tree'])
} catch {
  console.error('当前目录不是 git 仓库。')
  process.exit(1)
}

const changed = run('git', ['status', '--porcelain']).trim()

// 工作区干净，但可能有上次推送失败、还压在本地没发出去的提交
let ahead = 0
try {
  ahead = Number(run('git', ['rev-list', '--count', '@{u}..HEAD']).trim())
} catch {
  ahead = 0
}

if (!changed && ahead === 0) {
  console.log('没有改动，跳过。')
  process.exit(0)
}

if (!changed && ahead > 0) {
  console.log(`工作区干净，但有 ${ahead} 个提交还没推送。`)
}

/* ---------------- 构建自检（只针对未提交的改动） ---------------- */

if (!skipCheck && changed) {
  step('构建自检')

  const result = spawnSync(
    process.execPath,
    ['node_modules/vitepress/bin/vitepress.js', 'build', 'docs'],
    { encoding: 'utf8', env: process.env }
  )

  if (result.status !== 0) {
    const output = `${result.stdout || ''}\n${result.stderr || ''}`

    // 只挑关键几行，别把整段 rollup 堆栈糊上来
    const highlights = output
      .split(/\r?\n/)
      .filter((line) => /dead link|error|Error|✖|failed/i.test(line) && line.trim())
      .slice(0, 8)

    console.error('\n构建失败，已中止发布（线上保持原样）。')
    if (highlights.length) {
      console.error('\n问题在这里：')
      for (const line of highlights) console.error('  ' + line.trim())
    }
    console.error('\n常见原因：')
    console.error('  1. 链接指向了不存在的页面 —— 检查 /xxx/yyy 是否还在')
    console.error('  2. Markdown 语法错 —— 表格列数不齐、代码块没闭合')
    console.error('  3. 确定要跳过检查：pnpm ship --no-check "说明"')
    process.exit(1)
  }

  console.log('✓ 构建通过')
}

/* ---------------- 提交推送 ---------------- */

if (changed) {
  step('暂存改动')
  run('git', ['add', '-A'], { stdio: 'inherit' })

  step(`提交：${message}`)
  run('git', ['commit', '-m', message], { stdio: 'inherit' })
}

step('推送')
try {
  // stdio: inherit 才能在需要时把登录窗口/提示交给终端
  run('git', ['push', 'origin', 'HEAD'], { stdio: 'inherit' })
} catch {
  console.error('\n推送失败。常见原因：')
  console.error('  1. 首次使用还没登录 —— 在终端里手动跑一次 git push，浏览器授权即可')
  console.error('  2. 加速工具没开 —— hosts 里 github.com 指向 127.0.0.1，连不上')
  console.error('  3. 远端有新提交 —— git pull --rebase 后再 ship')
  process.exit(1)
}

console.log('\n✓ 已推送，GitHub Actions 大约 1 分钟后部署完成')
console.log('  https://github.com/Yooldon/yooldon.github.io/actions')
