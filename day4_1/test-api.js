#!/usr/bin/env node
/**
 * 2slides API Direct Test
 * Tests the API connection and performs basic operations
 */

const API_KEY = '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';
const BASE_URL = 'https://api.2slides.com/api/v1';

async function testConnection() {
  console.log('\n╔════════════════════════════════════════════════════════════╗');
  console.log('║         2slides API - Direct Connection Test              ║');
  console.log('╚════════════════════════════════════════════════════════════╝\n');

  console.log('🔌 Testing API connection...\n');

  try {
    const response = await fetch(`${BASE_URL}/themes/search?query=business&limit=3`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${API_KEY}`,
        'Content-Type': 'application/json'
      }
    });

    console.log(`✅ API Response Status: ${response.status} ${response.statusText}\n`);

    if (response.ok) {
      const data = await response.json();

      console.log('📊 API Response Data:\n');
      console.log(JSON.stringify(data, null, 2));

      if (data.themes && data.themes.length > 0) {
        console.log('\n✨ Success! Available themes:\n');
        data.themes.forEach((theme, i) => {
          console.log(`${i + 1}. ${theme.name || 'N/A'}`);
          console.log(`   ID: ${theme.id}`);
          console.log('');
        });

        // Test slides generation
        console.log('━'.repeat(60));
        console.log('\n🚀 Testing slides generation...\n');

        const generateResponse = await fetch(`${BASE_URL}/slides/generate`, {
          method: 'POST',
          headers: {
            'Authorization': `Bearer ${API_KEY}`,
            'Content-Type': 'application/json'
          },
          body: JSON.stringify({
            themeId: data.themes[0].id,
            userInput: 'Create a professional business presentation about digital transformation',
            responseLanguage: 'English',
            mode: 'sync'
          })
        });

        console.log(`✅ Generation Response Status: ${generateResponse.status}\n`);

        if (generateResponse.ok) {
          const genData = await generateResponse.json();
          console.log('📝 Generated Presentation:\n');
          console.log(JSON.stringify(genData, null, 2));

          if (genData.downloadUrl) {
            console.log('\n✨ SUCCESS! Presentation generated:\n');
            console.log(`📥 Download URL: ${genData.downloadUrl}\n`);
          }
        } else {
          const errorText = await generateResponse.text();
          console.log('❌ Generation failed:');
          console.log(errorText);
        }
      }
    } else {
      const errorText = await response.text();
      console.log('❌ API Error:');
      console.log(errorText);
    }

  } catch (error) {
    console.error('❌ Connection Error:', error.message);
    console.log('\n🔍 Troubleshooting:');
    console.log('  • Check internet connection');
    console.log('  • Verify API key is correct');
    console.log('  • Check 2slides service status');
  }
}

// Run test
testConnection().catch(console.error);
