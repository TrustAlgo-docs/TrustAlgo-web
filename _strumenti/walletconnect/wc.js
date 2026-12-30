// Wallet list and QR code (WalletConnect). Loaded by /connect only when the client presses "Other wallets".
import { EthereumProvider } from '@walletconnect/ethereum-provider';
export async function open(projectId, name) {
  const p = await EthereumProvider.init({
    projectId, optionalChains: [42161], showQrModal: true, disableProviderPing: true, telemetryEnabled: false,
    optionalMethods: ['eth_signTypedData_v4'], optionalEvents: ['chainChanged', 'accountsChanged'],
    metadata: { name, description: name, url: location.origin, icons: [location.origin + '/logo.png'] },
    qrModalOptions: { themeMode: 'dark', themeVariables: { '--wcm-font-family': 'Inter, sans-serif', '--wcm-accent-color': '#79b8b8', '--wcm-z-index': '1000' } }
  });
  if (p.session) { try { await p.disconnect(); } catch (_) {} }          // always start from a fresh choice of wallet
  await p.connect();
  const ns = p.session?.namespaces?.eip155;
  const acc = (ns?.accounts || []).map(a => a.split(':')).find(a => a[1] === '42161');
  if (!acc) { try { await p.disconnect(); } catch (_) {} throw new Error('WC_NO_ARBITRUM'); }
  if (!(ns.methods || []).includes('eth_signTypedData_v4')) { try { await p.disconnect(); } catch (_) {} throw new Error('WC_NO_SIGN'); }
  return {
    isWC: true,
    end: () => p.disconnect().catch(() => {}),
    async request({ method, params }) {
      if (method === 'eth_requestAccounts') return [acc[2]];
      if (method === 'eth_chainId') return '0xa4b1';
      if (method === 'wallet_switchEthereumChain') return null;
      // The chain must be named: the library follows the wallet's current network (often Ethereum), and MetaMask refuses a
      // signature whose domain is on another one. Naming Arbitrum makes the wallet move to it by itself.
      try { return await p.signer.request({ method, params }, 'eip155:42161'); }
      catch (e) { if ((e?.code >= 5000 && e.code < 5003) || /reject|denied|cancel/i.test(e?.message || '')) throw Object.assign(new Error('rejected'), { code: 4001 }); throw e; }
    }
  };
}
