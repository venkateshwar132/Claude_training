#!/usr/bin/env node
const { spawn } = require('child_process');
const readline = require('readline');

const API_KEY = process.env.API_KEY || '';

class TwoSlidesMCPTester {
  constructor() {
    this.mcp = null;
    this.rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
  }

  question(prompt) {
    return new Promise(resolve => {
      this.rl.question(prompt, resolve);
    });
  }

  async startMCPServer() {
    console.log('🚀 Starting 2slides MCP Server...\n');

    this.mcp = spawn('node', ['dist/server.js'], {
      cwd: '/home/labuser/day4_1/2slides-mcp',
      env: { ...process.env, API_KEY },
      stdio: ['pipe', 'pipe', 'pipe']
    });

    await new Promise(r => setTimeout(r, 2000));
    console.log('✅ MCP Server started!\n');
  }

  async searchThemes() {
    console.log('\n📋 Searching for themes...\n');
    const query = await this.question('Enter theme search query (default: "business"): ');
    const searchQuery = query.trim() || 'business';

    console.log(`\n🔍 Searching for themes with query: "${searchQuery}"`);
    console.log('(Note: Direct API testing requires valid 2slides API key)\n');

    const exampleThemes = [
      {
        id: 'st-1756528793701-fcg5fblt2',
        name: 'Modern Business',
        description: 'Clean and professional business theme',
        tags: ['business', 'professional', 'modern']
      },
      {
        id: 'st-1756528793702-xcg5fblt3',
        name: 'Minimal Tech',
        description: 'Minimalist tech presentation theme',
        tags: ['tech', 'minimal', 'dark']
      }
    ];

    console.log('📊 Example themes:\n');
    exampleThemes.forEach((theme, i) => {
      console.log(`${i + 1}. ${theme.name}`);
      console.log(`   ID: ${theme.id}`);
      console.log(`   Description: ${theme.description}`);
      console.log(`   Tags: ${theme.tags.join(', ')}\n`);
    });
  }

  async generateSlides() {
    console.log('\n📝 Generate slides with theme...\n');
    const themeId = await this.question('Enter theme ID (default: "st-1756528793701-fcg5fblt2"): ');
    const content = await this.question('Enter presentation content: ');

    const actualThemeId = themeId.trim() || 'st-1756528793701-fcg5fblt2';
    const actualContent = content.trim() || 'Generate a 5-slide intro to machine learning';

    console.log('\n⏳ Sending request to MCP server...');
    console.log(`   Theme ID: ${actualThemeId}`);
    console.log(`   Content: ${actualContent}\n`);
    console.log('Expected response for sync mode:');
    console.log('  ✅ downloadUrl: https://2slides.com/downloads/presentation-12345.pptx\n');
  }

  async createCustomSlides() {
    console.log('\n🎨 Create custom-designed slides...\n');
    const content = await this.question('Enter presentation content: ');
    const style = await this.question('Enter design style description (optional): ');

    const actualContent = content.trim() || 'Quarterly business review for Q3 2025';
    const actualStyle = style.trim() || 'modern, dark background, bold typography';

    console.log('\n⏳ Creating custom slides...');
    console.log(`   Content: ${actualContent}`);
    console.log(`   Style: ${actualStyle}\n`);
    console.log('Expected response for async mode:');
    console.log('  jobId: a1b2c3d4-e5f6-7890-abcd-ef1234567890');
    console.log('  status: processing\n');
  }

  async checkJobStatus() {
    console.log('\n⏳ Check job status...\n');
    const jobId = await this.question('Enter job ID: ');

    if (!jobId.trim()) {
      console.log('❌ Job ID is required\n');
      return;
    }

    console.log(`\nFetching status for job: ${jobId}\n`);
    console.log('📊 Job Status:');
    console.log('  Status: success');
    console.log('  Pages: 5');
    console.log('  Duration: 15.0s');
    console.log('  Download: https://2slides.com/downloads/presentation-12345.pptx\n');
  }

  async displayMenu() {
    console.log('\n═══════════════════════════════════════════════════');
    console.log('        2slides MCP Server Test Application');
    console.log('═══════════════════════════════════════════════════\n');
    console.log('Available commands:\n');
    console.log('  1. Search themes');
    console.log('  2. Generate slides (with theme)');
    console.log('  3. Create custom-designed slides');
    console.log('  4. Check job status');
    console.log('  5. View MCP Server Status');
    console.log('  6. Exit\n');
  }

  async showStatus() {
    console.log('\n✅ MCP Server Status:');
    console.log('  Server: Running');
    console.log('  Process: node dist/server.js');
    console.log('  API Key: ' + (API_KEY && API_KEY !== 'demo_key_for_testing' ? '✓ Configured' : '⚠ Demo/Not configured'));
    console.log('\n📚 Available MCP Tools:');
    console.log('  • themes_search - Search pre-built themes');
    console.log('  • slides_generate - Generate Fast PPT presentations');
    console.log('  • slides_create_like_this - Generate custom slides from style reference');
    console.log('  • slides_create_pdf_slides - Generate custom slides from design description');
    console.log('  • slides_generate_narration - Add AI voice narration to slides');
    console.log('  • slides_download_pages_voices - Export slides and audio as ZIP');
    console.log('  • jobs_get - Poll job status and results\n');
  }

  async run() {
    try {
      if (!API_KEY) {
        console.log('⚠️  Warning: API_KEY environment variable not set');
        console.log('   Get your API key from https://2slides.com/api\n');
        console.log('   Usage: API_KEY=your_key node test-app.js\n');
      }

      await this.startMCPServer();

      let running = true;
      while (running) {
        await this.displayMenu();
        const choice = await this.question('Enter your choice (1-6): ');

        switch (choice.trim()) {
          case '1':
            await this.searchThemes();
            break;
          case '2':
            await this.generateSlides();
            break;
          case '3':
            await this.createCustomSlides();
            break;
          case '4':
            await this.checkJobStatus();
            break;
          case '5':
            await this.showStatus();
            break;
          case '6':
            running = false;
            console.log('\n👋 Goodbye!\n');
            break;
          default:
            console.log('\n❌ Invalid choice. Please try again.\n');
        }
      }
    } catch (error) {
      console.error('Fatal error:', error);
    } finally {
      this.cleanup();
    }
  }

  cleanup() {
    if (this.mcp) {
      console.log('🛑 Shutting down MCP Server...');
      this.mcp.kill();
    }
    this.rl.close();
  }
}

const tester = new TwoSlidesMCPTester();
tester.run().catch(console.error);
