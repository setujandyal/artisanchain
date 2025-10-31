#!/usr/bin/env python3
"""
ArtisanChain Application Runner
Quick start script for the ArtisanChain desktop application
"""

import sys
import os

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = ['tkinter', 'sqlite3', 'matplotlib', 'qrcode', 'PIL']
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'PIL':
                import PIL
            elif package == 'qrcode':
                import qrcode
            elif package == 'matplotlib':
                import matplotlib
            elif package == 'tkinter':
                import tkinter
            elif package == 'sqlite3':
                import sqlite3
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install missing packages with:")
        print("   pip install matplotlib qrcode pillow")
        return False
    
    print("✅ All dependencies are installed!")
    return True

def main():
    """Main entry point"""
    print("🎨 ArtisanChain - Blockchain for Handicrafts")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    # Check if main.py exists
    if not os.path.exists('main.py'):
        print("❌ main.py not found!")
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    print("\n🚀 Starting ArtisanChain application...")
    print("📱 Demo Accounts:")
    print("   Admin: admin@artisanchain.com / admin123")
    print("   Kashmir: admin@kashmircrafts.com / admin123")
    print("   Jammu: info@jammuguild.com / admin123")
    print("   Ladakh: contact@ladakhartisans.org / admin123")
    print("\n" + "=" * 50)
    
    try:
        # Import and run the main application
        from main import ArtisanChainApp
        app = ArtisanChainApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        input("\nPress Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()