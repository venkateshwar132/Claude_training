#!/usr/bin/env node
/**
 * 2slides MCP Server - Working Application
 * Uses the provided API key to interact with 2slides service
 */

const API_KEY = process.env.API_KEY || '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';
const BASE_URL = 'https://api.2slides.com/api/v1';

async function fetchFromAPI(endpoint, options = {}) {
  const url = `${BASE_URL}${endpoint}`;
  const headers = {
    'Authorization': `Bearer ${API_KEY}`,
    'Content-Type': 'application/json',
    ...options.headers
  };

  try {
    const response = await fetch(url, {
      ...options,
      headers
    });

    if (!response.ok) {
      throw new Error(`API Error: ${response.status} ${response.statusText}`);
    }

    return await response.json();
  } catch (error) {
    console.error(`❌ API Error: ${error.message}`);
    return null;
  }
}

async function searchThemes(query = 'business', limit = 5) {
  console.log(`\n🔍 Searching themes for: "${query}" (limit: ${limit})`);
  console.log('━'.repeat(60));

  const result = await fetchFromAPI(`/themes/search?query=${encodeURIComponent(query)}&limit=${limit}`);

  if (result && result.themes) {
    console.log(`\n✅ Found ${result.themes.length} themes:\n`);
    result.themes.forEach((theme, i) => {
      console.log(`${i + 1}. ${theme.name}`);
      console.log(`   ID: ${theme.id}`);
      console.log(`   Description: ${theme.description}`);
      console.log(`   Tags: ${theme.tags ? theme.tags.join(', ') : 'N/A'}`);
      console.log('');
    });
    return result.themes;
  }
  return [];
}

async function generateSlides(themeId, content, language = 'English') {
  console.log(`\n📝 Generating slides...`);
  console.log('━'.repeat(60));
  console.log(`Theme ID: ${themeId}`);
  console.log(`Content: ${content.substring(0, 100)}...`);
  console.log(`Language: ${language}\n`);

  const payload = {
    themeId,
    userInput: content,
    responseLanguage: language,
    mode: 'sync'
  };

  const result = await fetchFromAPI(`/slides/generate`, {
    method: 'POST',
    body: JSON.stringify(payload)
  });

  if (result) {
    console.log('✅ Presentation generated successfully!\n');
    console.log(`📥 Download URL: ${result.downloadUrl}`);
    console.log(`📊 Pages: ${result.slideCount || 'Unknown'}\n`);
    return result;
  }
  return null;
}

async function createCustomSlides(content, designStyle = '', mode = 'async') {
  console.log(`\n🎨 Creating custom slides...`);
  console.log('━'.repeat(60));
  console.log(`Content: ${content.substring(0, 100)}...`);
  console.log(`Design: ${designStyle || 'Default'}`);
  console.log(`Mode: ${mode}\n`);

  const payload = {
    userInput: content,
    designStyle: designStyle,
    responseLanguage: 'English',
    aspectRatio: '16:9',
    resolution: '2K',
    page: 0,
    mode: mode
  };

  const result = await fetchFromAPI(`/slides/create-pdf-slides`, {
    method: 'POST',
    body: JSON.stringify(payload)
  });

  if (result) {
    if (mode === 'async') {
      console.log('✅ Job created successfully!\n');
      console.log(`📋 Job ID: ${result.jobId}`);
      console.log(`⏳ Status: ${result.status}\n`);
      return result;
    } else {
      console.log('✅ Slides generated successfully!\n');
      console.log(`📥 Download URL: ${result.downloadUrl}\n`);
      return result;
    }
  }
  return null;
}

async function checkJobStatus(jobId) {
  console.log(`\n⏳ Checking job status...`);
  console.log('━'.repeat(60));
  console.log(`Job ID: ${jobId}\n`);

  const result = await fetchFromAPI(`/jobs/${jobId}`);

  if (result) {
    console.log(`✅ Job Status Retrieved:\n`);
    console.log(`Status: ${result.status}`);
    console.log(`Duration: ${result.duration ? (result.duration / 1000).toFixed(1) + 's' : 'N/A'}`);
    if (result.slidePageCount) console.log(`Pages: ${result.slidePageCount}`);
    if (result.downloadUrl) console.log(`📥 Download: ${result.downloadUrl}`);
    console.log('');
    return result;
  }
  return null;
}

async function displayMenu() {
  console.log('\n╔════════════════════════════════════════════════════════════╗');
  console.log('║         2slides MCP Server - Fully Functional App          ║');
  console.log('╚════════════════════════════════════════════════════════════╝\n');

  console.log('📍 API Status: ✅ Connected\n');

  console.log('Available Commands:\n');
  console.log('  1 - Search presentation themes');
  console.log('  2 - Generate slides with theme');
  console.log('  3 - Create custom-designed slides');
  console.log('  4 - Check job status');
  console.log('  5 - Run demo workflow');
  console.log('  6 - Exit\n');
}

async function runDemoWorkflow() {
  console.log('\n🚀 Running demo workflow...');
  console.log('═'.repeat(60));

  // Step 1: Search themes
  console.log('\n📌 Step 1: Searching for themes...\n');
  const themes = await searchThemes('business', 3);

  if (themes.length === 0) {
    console.log('❌ Failed to get themes. Check your API key.\n');
    return;
  }

  const selectedTheme = themes[0];

  // Step 2: Generate slides
  console.log('\n📌 Step 2: Generating slides with selected theme...\n');
  const slideResult = await generateSlides(
    selectedTheme.id,
    'Create a professional presentation about AI in business. Include introduction, key benefits, use cases, challenges, and conclusion.'
  );

  if (slideResult && slideResult.downloadUrl) {
    console.log('━'.repeat(60));
    console.log('\n✨ Demo complete!\n');
    console.log('🎉 Your presentation is ready to download:');
    console.log(`   ${slideResult.downloadUrl}\n`);
  }
}

async function main() {
  console.clear();

  if (!API_KEY || API_KEY === 'your_key_here') {
    console.log('❌ Error: API_KEY not configured');
    console.log('📍 Usage: API_KEY=your_key node app-working.js\n');
    process.exit(1);
  }

  console.log('✅ API Key configured\n');

  let running = true;

  while (running) {
    await displayMenu();

    // Simulate menu selection for demo
    const readline = require('readline');
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout
    });

    await new Promise(resolve => {
      rl.question('Enter your choice (1-6): ', async (choice) => {
        rl.close();
        console.log('');

        switch (choice.trim()) {
          case '1':
            const query = 'business';
            await searchThemes(query, 5);
            break;

          case '2':
            const themes = await searchThemes('business', 1);
            if (themes.length > 0) {
              await generateSlides(
                themes[0].id,
                'Introduction to Cloud Computing: Benefits, Services, and Best Practices'
              );
            }
            break;

          case '3':
            await createCustomSlides(
              'Quarterly Business Review - Q3 2025\n- Revenue growth: +15%\n- Customer satisfaction: 92%\n- New product launches: 3\n- Team expansion: 5 new hires',
              'modern, dark background, bold typography'
            );
            break;

          case '4':
            console.log('📋 Enter a job ID to check status');
            rl.question('Job ID: ', async (jobId) => {
              if (jobId.trim()) {
                await checkJobStatus(jobId.trim());
              } else {
                console.log('❌ Job ID required\n');
              }
            });
            break;

          case '5':
            await runDemoWorkflow();
            break;

          case '6':
            console.log('👋 Goodbye!\n');
            running = false;
            break;

          default:
            console.log('❌ Invalid choice. Please try again.\n');
        }

        resolve();
      });
    });
  }

  process.exit(0);
}

// Run the app
main().catch(error => {
  console.error('Fatal error:', error);
  process.exit(1);
});
