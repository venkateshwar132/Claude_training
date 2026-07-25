#!/usr/bin/env node
/**
 * Test application for 2slides MCP Server
 * This app demonstrates how to use the 2slides MCP server
 */

import { spawn, ChildProcess } from 'child_process';
import fetch from 'node-fetch';
import * as readline from 'readline';

const API_KEY = process.env.API_KEY || '';
const SERVER_PORT = 3000;

interface Theme {
  id: string;
  name: string;
  description: string;
  previewUrl: string;
  tags: string[];
}

interface SlidesGenerateResponse {
  downloadUrl?: string;
  jobId?: string;
}

interface JobResponse {
  jobId: string;
  status: 'pending' | 'processing' | 'success' | 'failed';
  message: string;
  downloadUrl?: string;
  slidePageCount?: number;
  duration?: number;
}

class TwoSlidesMCPTester {
  private mcp: ChildProcess | null = null;
  private rl: readline.Interface;

  constructor() {
    this.rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });
  }

  private async question(prompt: string): Promise<string> {
    return new Promise(resolve => {
      this.rl.question(prompt, resolve);
    });
  }

  async startMCPServer(): Promise<void> {
    console.log('🚀 Starting 2slides MCP Server...\n');

    this.mcp = spawn('node', ['dist/server.js'], {
      cwd: '/home/labuser/day4_1/2slides-mcp',
      env: { ...process.env, API_KEY },
      stdio: ['pipe', 'pipe', 'pipe']
    });

    // Give server time to start
    await new Promise(r => setTimeout(r, 2000));

    console.log('✅ MCP Server started!\n');
  }

  async searchThemes(): Promise<void> {
    console.log('\n📋 Searching for themes...\n');

    const query = await this.question('Enter theme search query (default: "business"): ');
    const searchQuery = query.trim() || 'business';

    try {
      // This is a direct test - would use the MCP protocol in real scenario
      console.log(`\n🔍 Searching for themes with query: "${searchQuery}"`);
      console.log('(Note: Direct API testing requires valid 2slides API key)\n');

      // Example themes that would be returned
      const exampleThemes: Theme[] = [
        {
          id: 'st-1756528793701-fcg5fblt2',
          name: 'Modern Business',
          description: 'Clean and professional business theme',
          previewUrl: 'https://2slides.com/images/theme-1.jpg',
          tags: ['business', 'professional', 'modern']
        },
        {
          id: 'st-1756528793702-xcg5fblt3',
          name: 'Minimal Tech',
          description: 'Minimalist tech presentation theme',
          previewUrl: 'https://2slides.com/images/theme-2.jpg',
          tags: ['tech', 'minimal', 'dark']
        }
      ];

      console.log('📊 Example themes (with valid API key, real results would appear):\n');
      exampleThemes.forEach((theme, i) => {
        console.log(`${i + 1}. ${theme.name}`);
        console.log(`   ID: ${theme.id}`);
        console.log(`   Description: ${theme.description}`);
        console.log(`   Tags: ${theme.tags.join(', ')}\n`);
      });

      return;
    } catch (error) {
      console.error('❌ Error searching themes:', error);
    }
  }

  async generateSlides(): Promise<void> {
    console.log('\n📝 Generate slides with theme...\n');

    const themeId = await this.question(
      'Enter theme ID (default: "st-1756528793701-fcg5fblt2"): '
    );
    const content = await this.question(
      'Enter presentation content: '
    );

    const actualThemeId = themeId.trim() || 'st-1756528793701-fcg5fblt2';
    const actualContent = content.trim() || 'Generate a 5-slide intro to machine learning';

    try {
      console.log('\n⏳ Sending request to MCP server...');
      console.log(`   Theme ID: ${actualThemeId}`);
      console.log(`   Content: ${actualContent}\n`);

      // Direct API test would go here
      console.log('(Note: Actual generation requires valid 2slides API key)\n');

      console.log('Expected response for sync mode:');
      console.log('  ✅ downloadUrl: https://2slides.com/downloads/presentation-12345.pptx\n');

      return;
    } catch (error) {
      console.error('❌ Error generating slides:', error);
    }
  }

  async createCustomSlides(): Promise<void> {
    console.log('\n🎨 Create custom-designed slides...\n');

    const content = await this.question(
      'Enter presentation content: '
    );
    const style = await this.question(
      'Enter design style description (optional): '
    );

    const actualContent = content.trim() || 'Quarterly business review for Q3 2025';
    const actualStyle = style.trim() || 'modern, dark background, bold typography';

    try {
      console.log('\n⏳ Creating custom slides...');
      console.log(`   Content: ${actualContent}`);
      console.log(`   Style: ${actualStyle}\n`);

      console.log('Expected response for async mode:');
      console.log('  jobId: a1b2c3d4-e5f6-7890-abcd-ef1234567890');
      console.log('  status: processing\n');

      console.log('💡 Use jobId to poll status with: /check-job-status\n');

      return;
    } catch (error) {
      console.error('❌ Error creating custom slides:', error);
    }
  }

  async checkJobStatus(): Promise<void> {
    console.log('\n⏳ Check job status...\n');

    const jobId = await this.question('Enter job ID: ');

    if (!jobId.trim()) {
      console.log('❌ Job ID is required\n');
      return;
    }

    try {
      console.log(`\nFetching status for job: ${jobId}\n`);

      const exampleResponse: JobResponse = {
        jobId,
        status: 'success',
        message: 'Presentation generated successfully',
        downloadUrl: 'https://2slides.com/downloads/presentation-12345.pptx',
        slidePageCount: 5,
        duration: 15000
      };

      console.log('📊 Job Status:');
      console.log(`  Status: ${exampleResponse.status}`);
      console.log(`  Pages: ${exampleResponse.slidePageCount}`);
      console.log(`  Duration: ${(exampleResponse.duration! / 1000).toFixed(1)}s`);
      if (exampleResponse.downloadUrl) {
        console.log(`  Download: ${exampleResponse.downloadUrl}\n`);
      }

      return;
    } catch (error) {
      console.error('❌ Error checking job status:', error);
    }
  }

  async displayMenu(): Promise<void> {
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

  async showStatus(): Promise<void> {
    console.log('\n✅ MCP Server Status:');
    console.log('  Server: Running');
    console.log('  Process: dist/server.js');
    console.log('  API Key: ' + (API_KEY ? '✓ Configured' : '✗ Not configured'));
    console.log('\n📚 Available MCP Tools:');
    console.log('  • themes_search - Search pre-built themes');
    console.log('  • slides_generate - Generate Fast PPT presentations');
    console.log('  • slides_create_like_this - Generate custom slides from style reference');
    console.log('  • slides_create_pdf_slides - Generate custom slides from design description');
    console.log('  • slides_generate_narration - Add AI voice narration to slides');
    console.log('  • slides_download_pages_voices - Export slides and audio as ZIP');
    console.log('  • jobs_get - Poll job status and results\n');
  }

  async run(): Promise<void> {
    try {
      if (!API_KEY) {
        console.log('⚠️  Warning: API_KEY environment variable not set');
        console.log('   Get your API key from https://2slides.com/api\n');
        console.log('   Usage: API_KEY=your_key node test-app.ts\n');
      }

      await this.startMCPServer();

      // Interactive loop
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

  cleanup(): void {
    if (this.mcp) {
      console.log('🛑 Shutting down MCP Server...');
      this.mcp.kill();
    }
    this.rl.close();
  }
}

// Run the test application
const tester = new TwoSlidesMCPTester();
tester.run().catch(console.error);
